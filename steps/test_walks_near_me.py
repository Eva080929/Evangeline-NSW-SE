import pytest
from pages.walks_near_me_page import WalksNearMePage

@pytest.mark.smoke
def test_verify_user_can_perform_a_location_search(page, base_url):
    """Verify that user can search for a valid location and see pins on the map."""
    walks_page = WalksNearMePage(page)
    walks_page.open_page(base_url)
    walks_page.search_location("Haymarket")

    pins = walks_page.count_pins()
    assert pins > 0, "Expected at least one pin on the map after searching"
    print("Location search successful – pins are visible on the map.")


@pytest.mark.regression
def test_verify_each_category_has_at_least_one_pin(page, base_url):
    walks_page = WalksNearMePage(page)
    walks_page.open_page(base_url)
    walks_page.search_location("Haymarket")
    walks_page.verify_each_category_has_pins()

@pytest.mark.functional
def test_verify_only_open_space_pins_are_visible(page, base_url):
    walks_page = WalksNearMePage(page)
    walks_page.open_page(base_url)
    walks_page.search_location("Haymarket")
    walks_page.verify_only_open_space_pins_visible()

@pytest.mark.ui
def test_verify_tumbalong_park_pin_displays_distance(page, base_url):
    walks_page = WalksNearMePage(page)
    walks_page.open_page(base_url)
    walks_page.search_location("Haymarket")
    walks_page.verify_tumbalong_park_pin_displays_distance()



