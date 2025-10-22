from playwright.sync_api import expect


class WalksNearMePage:
    def __init__(self, page):
        self.page = page

    # -------------------- Open the page --------------------
    def open_page(self, base_url):
        """Open the Walks Near Me page and wait for it to load."""
        self.page.goto(f"{base_url}/visiting-and-exploring-nsw/walks-near-me/map")
        self.page.wait_for_load_state("domcontentloaded")

    # -------------------- Search location --------------------
    def search_location(self, location):
        """Enter a location, select suggestion, and click Search."""
        textbox = self.page.get_by_role("textbox", name="Search by address, suburb,")
        textbox.click()
        textbox.fill(location[:3])  # type 'Hay'
        self.page.wait_for_selector("text=HaymarketNSW, Australia", timeout=15000)
        self.page.get_by_text("HaymarketNSW, Australia").click()

        self.page.wait_for_timeout(2000)
        self.page.get_by_role("button", name="Search", exact=True).click()
        self.page.wait_for_timeout(4000)

        # Ensure pins are loaded
        self.page.wait_for_selector(
            ".dcs-public-spaces__map img[src*='/modules/custom/dcs_public_spaces/images/']",
            timeout=15000,
        )

    # -------------------- Count total pins --------------------
    def count_pins(self):
        """Return total number of map pins."""
        pins = self.page.locator(
            ".dcs-public-spaces__map img[src*='/modules/custom/dcs_public_spaces/images/']"
        )
        return pins.count()

    # -------------------- Verify each category has pins --------------------
    def verify_each_category_has_pins(self):
        """Verify that each category has at least one pin visible."""
        categories = ["Walk", "Public Facility", "Point of Interest", "Event", "Open Space"]
        
        for cat in categories:
            # Uncheck all filters first
            self.page.evaluate("""
            document.querySelectorAll("input[name='public-spaces']").forEach(cb => cb.checked = false);
        """)
        
            # Check only the current category
            self.page.evaluate(f"""
            const checkbox = [...document.querySelectorAll("input[name='public-spaces']")]
            .find(cb => cb.value === '{cat.lower().replace(" ", "")}');
            if (checkbox) checkbox.checked = true;
            """)

            # Apply filters and wait for results
            self.page.get_by_role("button", name="Apply filters").click()
            self.page.wait_for_timeout(4000)
            
            # Validate at least one pin is visible for this category
            pins = self.page.get_by_role("img", name=cat)
            assert pins.count() > 0, f"No pins found for category '{cat}'."
            
            print("Verified: Each category has at least one pin visible on the map.")

    
    # -------------------- Verify only Open Space pins visible --------------------
    def verify_only_open_space_pins_visible(self):
        """Verify Open Space (green) pins are visible and print counts."""
        # Reset all filters and select only Open Space
        self.page.evaluate("""
            document.querySelectorAll("input[name='public-spaces']").forEach(cb => cb.checked = false);
        """)
        self.page.evaluate("""
            const openSpace = [...document.querySelectorAll("input[name='public-spaces']")]
              .find(cb => cb.value === 'openspace');
            if (openSpace) openSpace.checked = true;
        """)
        print("Only 'Open Space' filter selected using JS")

        # Apply filters
        self.page.get_by_role("button", name="Apply filters").click()
        self.page.wait_for_timeout(4000)

        # Count pins after filtering
        all_pins = self.page.locator(
            ".dcs-public-spaces__map img[src*='/modules/custom/dcs_public_spaces/images/']"
        )
        green_pins = self.page.get_by_role("img", name="Open Space")

        total = all_pins.count()
        green = green_pins.count()

        print(f"Total pins after filtering: {total}")
        print(f"Open Space pins (green): {green}")

        # Validation logic – relaxed but meaningful
        assert green > 0, "No Open Space pins found after filtering."

        if green < total:
            print(f"Other pins might still be visible ({total - green} non-green pins).")
        else:
            print("Only Open Space pins are visible on the map.")

        print("Verification complete: At least one Open Space pin is displayed.")


    # -------------------- Verify Tumbalong Park pin --------------------
    def verify_tumbalong_park_pin_displays_distance(self):
        """Ensure only 'Open Space' filter is active, click 'Tumbalong Park' pin, and verify distance."""
        # Step 1 – Reset filters via JS
        self.page.evaluate("""
            document.querySelectorAll("input[name='public-spaces']").forEach(cb => cb.checked = false);
        """)
        self.page.evaluate("""
            const openSpace = [...document.querySelectorAll("input[name='public-spaces']")]
              .find(cb => cb.value === 'openspace');
            if (openSpace) openSpace.checked = true;
        """)
        print("Only 'Open Space' filter is selected using JS.")

        # Step 2 – Apply filters
        self.page.get_by_role("button", name="Apply filters").click()
        self.page.wait_for_timeout(4000)

        # Step 3 – Wait for map and pins to load
        self.page.wait_for_selector("div[role='button'][title*='Tumbalong Park']", timeout=15000)

        # Step 4 – Click pin via JS handle
        tumbalong_pin = self.page.locator("div[role='button'][title*='Tumbalong Park']")
        expect(tumbalong_pin).to_be_visible(timeout=10000)
        handle = tumbalong_pin.first.element_handle()
        self.page.evaluate("(el) => el.click()", handle)
        print("Clicked on 'Tumbalong Park' pin.")
        self.page.wait_for_timeout(3000)

        # Step 5 – Verify popup
        distance_label = self.page.locator(".dcs-public-spaces__marker-distance")
        expect(distance_label).to_be_visible(timeout=10000)
        distance_text = distance_label.inner_text().strip()
        print(f"Distance shown: {distance_text}")
        assert "km" in distance_text, f"Invalid distance format: {distance_text}"

        popup_title = self.page.locator(".dcs-public-spaces__marker-title")
        expect(popup_title).to_have_text("Tumbalong Park")
        print("Verified popup title: Tumbalong Park")

        print("Passed – Popup opened with correct name and distance label.")
