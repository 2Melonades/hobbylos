from datetime import datetime


class Source:
    id: str
    name: str
    base_url: str
    scrape_strategy: str
    is_active: bool
    last_scraped: datetime
