from playwright.sync_api import sync_playwright

def test_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://engeto.cz/")

        # Přijetí cookies
        try:
            page.locator("#cookiescript_accept").click(timeout=5000)
            print("Cookies přijaty (klik na #cookiescript_accept)")
        except:
            print("Tlačítko cookies se nezobrazilo.")

        # Kliknutí na první odkaz
        link = page.locator("body > main > div:nth-child(1) > div > div > a")
        link.click()
        print("Kliknutí na odkaz proběhlo úspěšně")

        # Ověření URL
        current_url = page.url
        assert "https://engeto.cz/prehled-kurzu/" in current_url, f"Test selhal – aktuální URL: {current_url}"
        print("Test proběhl úspěšně")

        browser.close()


def test_contact_link():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://engeto.cz/")

        # Přijetí cookies
        try:
            page.locator("#cookiescript_accept").click(timeout=5000)
            print("Cookies přijaty (klik na #cookiescript_accept)")
        except:
            print("Tlačítko cookies se nezobrazilo.")

        # Najdeme e-mail
        email_link = page.locator("a[href^='mailto:']")
        assert email_link.is_visible(), "E-mail nebyl nalezen"
        href_value = email_link.get_attribute("href")
        assert "@" in href_value, "E-mail neobsahuje zavináč"
        print(f"E-mail nalezen: {href_value}")

        browser.close()


def test_kurzy_filter():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://engeto.cz/terminy/")

        # Přijetí cookies
        try:
            page.locator("#cookiescript_accept").click(timeout=5000)
            print("Cookies přijaty (klik na #cookiescript_accept)")
        except:
            print("Tlačítko cookies se nezobrazilo.")

        # Najdeme filtr
        filter_box = page.locator(".block-dates-filter__desktop")

        # Zaškrtneme technologie: Testování softwaru + Python
        checkbox_testing = filter_box.locator("#technology-testovani-softwaru")
        checkbox_testing.check()
        checkbox_python = filter_box.locator("#technology-python")
        checkbox_python.check()

        # Zaškrtneme délku kurzu: Dlouhodobé
        checkbox_long = filter_box.locator("#type-dlouhodobe")
        checkbox_long.check()

        # Vybereme všechny názvy kurzů
        h3_locator = page.locator(".dates-filter-product h3.title")
        h3_list = h3_locator.all()

        # Projdeme všechny viditelné kurzy a ověříme obsah
        for h3 in h3_list:
            if h3.is_visible():
                text = h3.inner_text()
                assert "Testing" in text or "Python" in text, f"Kurz neobsahuje 'Testing' ani 'Python': {text}"
                print(f"Viditelný kurz ok: {text}")

        browser.close()