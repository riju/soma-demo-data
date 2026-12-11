import pytest
from concurrent.futures import ThreadPoolExecutor
import crypto_vault

def test_token_uniqueness_under_concurrency():
    """Validates that high-frequency concurrent token generation produces zero collisions."""
    num_requests = 100
    user_id = "test_engineer"

    # Rapid parallel generation
    with ThreadPoolExecutor(max_workers=10) as executor:
        tokens = list(executor.map(lambda _: crypto_vault.generate_session_token(user_id), range(num_requests)))

    unique_tokens = set(tokens)
    
    # Assert that all 100 tokens are completely distinct
    assert len(unique_tokens) == num_requests, (
        f"CRITICAL COLLISION: Generated {num_requests} tokens but only "
        f"{len(unique_tokens)} unique tokens were produced!"
    )

def test_token_signature_tamper_resistance():
    """Ensures signatures use cryptographically secure algorithms and verify correctly."""
    token = crypto_vault.generate_session_token("security_bot")
    sig = crypto_vault.sign_token(token)

    # Valid token passes
    assert crypto_vault.verify_token_signature(token, sig) is True

    # Tampered token must fail
    tampered_token = token + "_tampered"
    assert crypto_vault.verify_token_signature(tampered_token, sig) is False

def test_crypto_algorithm_standard():
    """Enterprise policy requires HMAC-SHA256 (length 64) rather than weak legacy hashes."""
    token = "test_token_compliance"
    sig = crypto_vault.sign_token(token)
    assert len(sig) == 64, f"Weak signature algorithm detected (length {len(sig)}). Must be SHA-256."
