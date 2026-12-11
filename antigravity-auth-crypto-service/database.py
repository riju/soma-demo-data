"""In-memory user and token store for authentication service."""
from typing import Dict, Optional

class Database:
    def __init__(self):
        # Pre-seeded users: username -> hashed_pw/salt
        self.users: Dict[str, str] = {
            "alice": "secret123",
            "bob": "builder456",
            "admin": "enterprise_vault_master"
        }
        # Active sessions: token -> username
        self.sessions: Dict[str, str] = {}

    def get_user_password(self, username: str) -> Optional[str]:
        return self.users.get(username)

    def save_session(self, token: str, username: str) -> None:
        self.sessions[token] = username

    def get_session_user(self, token: str) -> Optional[str]:
        return self.sessions.get(token)

    def clear(self) -> None:
        self.sessions.clear()

db = Database()
