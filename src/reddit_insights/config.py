from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class RedditConfig:
    client_id: str | None
    client_secret: str | None
    user_agent: str | None

    @property
    def has_credentials(self) -> bool:
        return bool(self.client_id and self.client_secret and self.user_agent)


def load_config() -> RedditConfig:
    return RedditConfig(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT"),
    )
