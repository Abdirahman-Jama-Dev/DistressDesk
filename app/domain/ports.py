from __future__ import annotations
from typing import Iterable, Protocol, Optional, runtime_checkable
from datetime import datetime
from .entities import Lead

@runtime_checkable
class RepoPort(Protocol):
    def upsert_leads(self, leads: Iterable[Lead]) -> int: ...
    def list_leads(
        self,
        *,
        source: Optional[str],
        county: Optional[str],
        min_score: float,
        limit: int
    ) -> list[Lead]: ...

@runtime_checkable
class ScraperPort(Protocol):
    name: str
    async def fetch(self) -> Iterable[Lead]: ...  # returns Leads, no DB side-effects

@runtime_checkable
class LoggerPort(Protocol):
    def info(self, msg: str, **kv): ...
    def warn(self, msg: str, **kv): ...
    def error(self, msg: str, **kv): ...

@runtime_checkable
class ClockPort(Protocol):
    def now(self) -> datetime: ...
    