from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr


class UserPublic(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: str
    is_active: bool


class LoginRequest(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class Address(BaseModel):
    id: int
    user_id: int
    line_1: str
    line_2: Optional[str] = None
    city: str
    state: str
    postal_code: str
    country: str


class PaymentDetails(BaseModel):
    id: int
    user_id: int
    cardholder_name: str
    card_brand: str
    last_four: str
    expiry_month: int
    expiry_year: int
    billing_postal_code: str


class Purchase(BaseModel):
    id: int
    user_id: int
    item_name: str
    quantity: int
    total_cents: int
    status: str
    purchased_at: str


class Review(BaseModel):
    id: int
    user_id: int
    purchase_id: Optional[int] = None
    item_name: str
    rating: int
    comment: str
    created_at: str
