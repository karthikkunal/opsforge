import hashlib
import hmac

from opsforge_bridge.security import verify_gitlab_token, verify_hmac_signature


def test_token_verification():
    assert verify_gitlab_token("abc", "abc")
    assert not verify_gitlab_token("abc", "def")


def test_hmac_verification():
    body = b"payload"
    secret = "secret"
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    assert verify_hmac_signature(body, f"sha256={signature}", secret)
