from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "store.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                full_name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                is_active INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS addresses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL UNIQUE,
                line_1 TEXT NOT NULL,
                line_2 TEXT,
                city TEXT NOT NULL,
                state TEXT NOT NULL,
                postal_code TEXT NOT NULL,
                country TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS payment_details (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL UNIQUE,
                cardholder_name TEXT NOT NULL,
                card_brand TEXT NOT NULL,
                last_four TEXT NOT NULL,
                expiry_month INTEGER NOT NULL,
                expiry_year INTEGER NOT NULL,
                billing_postal_code TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS purchases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                item_name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                total_cents INTEGER NOT NULL,
                status TEXT NOT NULL,
                purchased_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                purchase_id INTEGER,
                item_name TEXT NOT NULL,
                rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
                comment TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (purchase_id) REFERENCES purchases(id) ON DELETE SET NULL
            );
            """
        )

        user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count:
            return

        users = [
            ("alice", "alice@mockstore.dev", "Alice Nguyen", "password123"),
            ("ben", "ben@mockstore.dev", "Ben Carter", "password123"),
            ("charlie", "charlie@mockstore.dev", "Charlie Singh", "password123"),
        ]
        conn.executemany(
            """
            INSERT INTO users (username, email, full_name, password_hash)
            VALUES (?, ?, ?, ?)
            """,
            [(u, e, n, hash_password(p)) for u, e, n, p in users],
        )

        conn.executemany(
            """
            INSERT INTO addresses
                (user_id, line_1, line_2, city, state, postal_code, country)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (1, "12 Harbour View", "Apt 4", "Sydney", "NSW", "2000", "Australia"),
                (2, "44 Station Road", None, "Melbourne", "VIC", "3000", "Australia"),
                (3, "8 River Lane", "Unit 2", "Brisbane", "QLD", "4000", "Australia"),
            ],
        )

        conn.executemany(
            """
            INSERT INTO payment_details
                (user_id, cardholder_name, card_brand, last_four, expiry_month, expiry_year, billing_postal_code)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (1, "Alice Nguyen", "Visa", "4242", 5, 2029, "2000"),
                (2, "Ben Carter", "Mastercard", "5454", 11, 2028, "3000"),
                (3, "Charlie Singh", "Amex", "0005", 1, 2030, "4000"),
            ],
        )

        conn.executemany(
            """
            INSERT INTO purchases
                (user_id, item_name, quantity, total_cents, status, purchased_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (1, "Mechanical Keyboard", 1, 14900, "delivered", "2026-06-01T10:30:00Z"),
                (1, "USB-C Hub", 2, 11800, "shipped", "2026-06-18T08:15:00Z"),
                (2, "Noise Cancelling Headphones", 1, 24900, "processing", "2026-06-22T13:45:00Z"),
                (3, "Webcam", 1, 8900, "delivered", "2026-05-29T09:05:00Z"),
                (3, "Laptop Stand", 1, 6400, "delivered", "2026-06-12T11:20:00Z"),
            ],
        )

        conn.executemany(
            """
            INSERT INTO reviews
                (user_id, purchase_id, item_name, rating, comment, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (1, 1, "Mechanical Keyboard", 5, "Solid build and great switches.", "2026-06-07T12:00:00Z"),
                (1, 2, "USB-C Hub", 4, "Works well, runs a little warm.", "2026-06-24T15:30:00Z"),
                (2, 3, "Noise Cancelling Headphones", 4, "Comfortable with strong battery life.", "2026-06-28T18:10:00Z"),
                (3, 4, "Webcam", 3, "Good picture, average microphone.", "2026-06-03T07:55:00Z"),
            ],
        )
