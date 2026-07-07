from __future__ import annotations

import sqlite3
from typing import Callable

from fastapi import APIRouter, Depends, HTTPException, status

from .auth import create_access_token, verify_static_credentials
from .database import get_connection
from .schemas import (
    Address,
    LoginRequest,
    PaymentDetails,
    Purchase,
    Review,
    Token,
    UserPublic,
)


def row_to_dict(row: sqlite3.Row | None) -> dict | None:
    return None if row is None else dict(row)


def list_rows(table: str) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def get_row_or_404(table: str, item_id: int) -> dict:
    with get_connection() as conn:
        row = conn.execute(f"SELECT * FROM {table} WHERE id = ?", (item_id,)).fetchone()
    item = row_to_dict(row)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


def create_auth_router() -> APIRouter:
    router = APIRouter(prefix="/auth", tags=["auth"])

    @router.post("/login", response_model=Token)
    def login(credentials: LoginRequest) -> Token:
        if not verify_static_credentials(credentials.username, credentials.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return Token(access_token=create_access_token(credentials.username))

    return router


def create_model_router(auth_dependency: Callable | None = None) -> APIRouter:
    dependencies = [Depends(auth_dependency)] if auth_dependency else []
    router = APIRouter(dependencies=dependencies)

    @router.get("/users", response_model=list[UserPublic], tags=["users"])
    def list_users() -> list[dict]:
        return list_rows("users")

    @router.get("/users/{user_id}", response_model=UserPublic, tags=["users"])
    def get_user(user_id: int) -> dict:
        return get_row_or_404("users", user_id)

    @router.get("/users/{user_id}/address", response_model=Address, tags=["addresses"])
    def get_user_address(user_id: int) -> dict:
        with get_connection() as conn:
            row = conn.execute("SELECT * FROM addresses WHERE user_id = ?", (user_id,)).fetchone()
        address = row_to_dict(row)
        if address is None:
            raise HTTPException(status_code=404, detail="Address not found")
        return address

    @router.get("/users/{user_id}/payment-details", response_model=PaymentDetails, tags=["payment_details"])
    def get_user_payment_details(user_id: int) -> dict:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM payment_details WHERE user_id = ?",
                (user_id,),
            ).fetchone()
        payment_details = row_to_dict(row)
        if payment_details is None:
            raise HTTPException(status_code=404, detail="Payment details not found")
        return payment_details

    @router.get("/users/{user_id}/purchases", response_model=list[Purchase], tags=["purchases"])
    def list_user_purchases(user_id: int) -> list[dict]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM purchases WHERE user_id = ? ORDER BY purchased_at DESC",
                (user_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    @router.get("/users/{user_id}/reviews", response_model=list[Review], tags=["reviews"])
    def list_user_reviews(user_id: int) -> list[dict]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM reviews WHERE user_id = ? ORDER BY created_at DESC",
                (user_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    @router.get("/addresses", response_model=list[Address], tags=["addresses"])
    def list_addresses() -> list[dict]:
        return list_rows("addresses")

    @router.get("/addresses/{address_id}", response_model=Address, tags=["addresses"])
    def get_address(address_id: int) -> dict:
        return get_row_or_404("addresses", address_id)

    @router.get("/payment-details", response_model=list[PaymentDetails], tags=["payment_details"])
    def list_payment_details() -> list[dict]:
        return list_rows("payment_details")

    @router.get("/payment-details/{payment_details_id}", response_model=PaymentDetails, tags=["payment_details"])
    def get_payment_details(payment_details_id: int) -> dict:
        return get_row_or_404("payment_details", payment_details_id)

    @router.get("/purchases", response_model=list[Purchase], tags=["purchases"])
    def list_purchases() -> list[dict]:
        return list_rows("purchases")

    @router.get("/purchases/{purchase_id}", response_model=Purchase, tags=["purchases"])
    def get_purchase(purchase_id: int) -> dict:
        return get_row_or_404("purchases", purchase_id)

    @router.get("/reviews", response_model=list[Review], tags=["reviews"])
    def list_reviews() -> list[dict]:
        return list_rows("reviews")

    @router.get("/reviews/{review_id}", response_model=Review, tags=["reviews"])
    def get_review(review_id: int) -> dict:
        return get_row_or_404("reviews", review_id)

    return router
