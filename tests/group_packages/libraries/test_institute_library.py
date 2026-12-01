import unittest

from tests.group_packages import scraper_test_case


class TestInstituteLibrary(scraper_test_case.ScraperTestCase):
    module = "libraries.institute_library"

    def test_event(self):
        reading = self.event("Listen Here", "2026-12-08T19:00:00-05:00")
        self.assertEqual(
            reading.online_address,
            "https://institutelibrary.org/calendar/listen-here-12-8-26",
        )
        self.assertIn("short stories", reading.description)
        self.assertTrue(
            reading.picture.startswith("https://images.squarespace-cdn.com/")
        )
        self.assertEqual(reading.physical_address.street, "847 Chapel St")

    def test_recurring_series_is_one_event_per_date(self):
        jazz = [e.begins_on for e in self.events if e.title == "Friday Night Jazz"]
        self.assertEqual(
            jazz,
            [
                "2026-12-04T17:15:00-05:00",
                "2026-12-11T17:15:00-05:00",
                "2026-12-18T17:15:00-05:00",
            ],
        )

    def test_past_listings_are_left_out(self):
        self.assertNotIn("Glorious Index", self.titles())  # Began before recording


if __name__ == "__main__":
    unittest.main()
