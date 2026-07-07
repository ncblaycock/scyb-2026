# FastAPI Mock Store API

This exercise provides a small SQLite-backed FastAPI API with two versions:

- `/api/v1`: open endpoints with no authentication.
- `/api/v2`: the same model endpoints protected with JWT bearer tokens.

The API exposes:

- `users`
- `addresses`
- `payment_details`
- `purchases`
- `reviews`

Each user has one address, one payment details record, many purchases, and many reviews.

## Setup

```bash
cd fastapi_store_api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Open the interactive docs:

```text
http://127.0.0.1:8000/docs
```

The SQLite database is created automatically at `store.db` when the API starts.

## Secured Version Credentials

| Username | Password |
|---|---|
| `406_cadets` | `scyb_rulez` |

## Open Version

Example unauthenticated request:

```bash
curl http://127.0.0.1:8000/api/v1/users
```

## Secured Version

First request a token with the static username and password:

```bash
curl -X POST http://127.0.0.1:8000/api/v2/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"406_cadets","password":"scyb_rulez"}'
```

Then call secured endpoints with the returned JWT:

```bash
curl http://127.0.0.1:8000/api/v2/users \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

Without a valid bearer token, `/api/v2` endpoints return `401 Unauthorized` or `403 Forbidden`.

## Endpoint Summary

Both `/api/v1` and `/api/v2` expose:

| Endpoint | Description |
|---|---|
| `/users` | List users |
| `/users/{user_id}` | Get one user |
| `/users/{user_id}/address` | Get a user's address |
| `/users/{user_id}/payment-details` | Get a user's payment details |
| `/users/{user_id}/purchases` | List a user's purchases |
| `/users/{user_id}/reviews` | List a user's reviews |
| `/addresses` | List addresses |
| `/addresses/{address_id}` | Get one address |
| `/payment-details` | List payment details |
| `/payment-details/{payment_details_id}` | Get one payment details record |
| `/purchases` | List purchases |
| `/purchases/{purchase_id}` | Get one purchase |
| `/reviews` | List reviews |
| `/reviews/{review_id}` | Get one review |

Only `/api/v2` also exposes:

| Endpoint | Description |
|---|---|
| `/auth/login` | Exchange the static username and password for a JWT |
