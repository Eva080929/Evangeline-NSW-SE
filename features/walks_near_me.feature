Feature: NSW Walks Near Me Map Verification
  As a user of the NSW Walks Near Me map
  I want to search for a location and apply filters
  So that I can see accurate pins and location information on the map

  Background:
    Given the user is on the "Walks Near Me" page

  @smoke
  Scenario: Verify at least one pin of each key category is visible on the map
    When the user searches for "Haymarket" and clicks Search
    Then at least one pin of each key category (Open Space, Public Facility, Point of Interest, Event) should be visible on the map

  @functional
  Scenario: Verify only Open Space pins are visible when filtered
    When the user searches for "Haymarket" and clicks Search
    And the user selects only "Open Space" and clicks Apply Filters
    Then only Open Space (green) pins should be visible on the map

  @ui
  Scenario: Verify clicking Tumbalong Park pin displays distance
    When the user searches for "Haymarket" and clicks Search
    And the user clicks on the pin labelled "Tumbalong Park"
    Then the popup should display the text "Approximately 0.64km away"
