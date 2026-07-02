from __future__ import annotations

from dataclasses import asdict, dataclass
from urllib.parse import urlencode


@dataclass(frozen=True)
class SearchPlan:
    subreddit: str
    query: str
    sort: str = "relevance"
    limit: int = 25
    timeframe: str = "all"

    def to_dict(self) -> dict:
        return asdict(self)


def build_search_url(plan: SearchPlan) -> str:
    params = urlencode(
        {
            "q": plan.query,
            "restrict_sr": "1",
            "sort": plan.sort,
            "t": plan.timeframe,
            "limit": str(plan.limit),
        }
    )
    return f"https://www.reddit.com/r/{plan.subreddit}/search.json?{params}"


def default_pilot_plans() -> list[SearchPlan]:
    return [
        SearchPlan(subreddit="Entrepreneur", query="customer pain point"),
        SearchPlan(subreddit="smallbusiness", query="why customers do not buy"),
        SearchPlan(subreddit="marketing", query="what is not working"),
        SearchPlan(subreddit="copywriting", query="objections OR hooks"),
        SearchPlan(subreddit="PPC", query="campaign fatigue OR rising CPA"),
        SearchPlan(subreddit="SaaS", query="feature requests OR churn reasons"),
    ]
