class WalksLocators:
    # Search section
    SEARCH_INPUT = "input#location-search"
    SEARCH_SUGGESTION = ".autocomplete__option"
    SEARCH_BUTTON = "button[type='submit']"

    # Map and results section
    MAP_CONTAINER = ".dcs-public-spaces__map"
    MAP_PINS = ".dcs-public-spaces__map img[src*='/modules/custom/dcs_public_spaces/images/']"
    OPEN_SPACE_PINS = "img[src*='marker-openspace']"
    NO_RESULTS_MESSAGE = ".nsw-results__empty"

    # Filters section
    FILTER_GROUP = ".nsw-filters__group"
    APPLY_FILTERS_BUTTON = "button:has-text('Apply filters')"

    # Individual filter labels (for clarity)
    FILTER_WALK = "label[for='walk']"
    FILTER_PUBLIC_FACILITY = "label[for='publicfacility']"
    FILTER_POINT_OF_INTEREST = "label[for='pointofinterest']"
    FILTER_EVENT = "label[for='event']"
    FILTER_OPEN_SPACE = "label[for='openspace']"

    # Zoom controls
    ZOOM_IN_BUTTON = "button[title='Zoom in']"
    ZOOM_OUT_BUTTON = "button[title='Zoom out']"

    # Popup content
    PIN_POPUP_TITLE = "text=Tumbalong Park"
    PIN_POPUP_DISTANCE = "text=Approximately 0.64km away"
