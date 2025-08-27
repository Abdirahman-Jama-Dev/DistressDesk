from __future__ import annotations
from typing import Optional, List
from .ports import RepoPort, ScraperPort, LoggerPort
from .entities import Lead

class IngestLeadsUC:
    """
    Orchestrates scraping (read-only) and persistence (via repo).
    Pure application logic; scrapers do I/O, but the UC remains framework-agnostic.
    """
    def __init__(self, repo: RepoPort, scrapers: list[ScraperPort], logger: LoggerPort):
        self.repo = repo
        self.scrapers = scrapers
        self.logger = logger

    async def run(self) -> int:
        all_leads: list[Lead] = []
        for s in self.scrapers:
            try:
                leads_iter = await s.fetch()
                leads = list(leads_iter)
                self.logger.info("scraper_ok", scraper=s.name, count=len(leads))
                all_leads.extend(leads)
            except Exception as e:
                self.logger.error("scraper_fail", scraper=getattr(s, "name", type(s).__name__), error=str(e))
        return self.repo.upsert_leads(all_leads)

class ListLeadsUC:
    """Read-only query of leads with filters."""
    def __init__(self, repo: RepoPort):
        self.repo = repo

    def run(
        self,
        *,
        source: Optional[str],
        county: Optional[str],
        min_score: float = 0.0,
        limit: int = 500
    ) -> list[Lead]:
        return self.repo.list_leads(source=source, county=county, min_score=min_score, limit=limit)
