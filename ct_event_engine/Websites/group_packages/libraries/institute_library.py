from calendar_event_engine.publishers.mobilizon.types import EventParameters
from calendar_event_engine.types.generics import GenericAddress

from ct_event_engine.Websites.group_packages.platforms import (
    SquarespaceEventsScraper,
)


class InstituteLibraryScraper(SquarespaceEventsScraper):
    """https://institutelibrary.org/ — Squarespace event collection."""

    name = "The Institute Library"
    url = "https://institutelibrary.org"
    collections = ["calendar"]
    address = GenericAddress(
        latitude=41.30598129042223,
        longitude=-72.9246404880221,
        locality="New Haven",
        postalCode="06510",
        street="847 Chapel St",
        region="CT",
        description="The Institute Library",
    )
    category = EventParameters.Categories.community
    tags = ["Library"]
    family_friendly = True
