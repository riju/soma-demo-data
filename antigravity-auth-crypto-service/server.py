from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
import database
import crypto_vault

app = FastAPI(title="Secure Internal Auth Gateway")

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(req: LoginRequest):
    expected_pw = database.db.get_user_password(req.username)
    if not expected_pw or expected_pw != req.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = crypto_vault.generate_session_token(req.username)
    signature = crypto_vault.sign_token(token)
    database.db.save_session(token, req.username)

    return {
        "access_token": token,
        "signature": signature
    }

@app.get("/secure-data")
def get_secure_data(authorization: str = Header(None), x_signature: str = Header(None)):
    if not authorization or not x_signature:
        raise HTTPException(status_code=400, detail="Missing auth headers")

    if not crypto_vault.verify_token_signature(authorization, x_signature):
        raise HTTPException(status_code=403, detail="Signature verification failed")

    user = database.db.get_session_user(authorization)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid session")

    return {"status": "ok", "confidential_payload": f"Welcome {user}. NPU telemetry active."}
