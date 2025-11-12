import pytest
from playwright.sync_api import sync_playwright, expect


@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  
        context = browser.new_context()
        yield context
        browser.close()

@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    page.goto("https://engeto.cz/")
    try:
        cookie_btn = page.locator("#cookiescript_accept")
        if cookie_btn.is_visible():
            cookie_btn.click()
    except:
        pass
    return page


def test_page(page):
    """Otestujeme, zda po kliknutí na "Kurzy programování" přejdeme na stránku s přehledem kurzů."""
    kurzy_link = page.get_by_role("link", name="Kurzy", exact=True)
    expect(kurzy_link).to_be_visible()
    kurzy_link.click()
    assert "prehled-kurzu" in page.url, f"Chyba, aktuální URL: {page.url}"


def test_contact_link(page):
    """Otestujeme, že je na stránce kontaktní e-mail."""
    email_link = page.locator("a[href^='mailto:']")
    expect(email_link).to_be_visible()

    href_value = email_link.get_attribute("href")
    assert href_value is not None, "E-mail nebyl nalezen"
    assert "@" in href_value, f"E-mail neobsahuje zavináč: {href_value}"


def test_kurzy_filter(page):
    """Otestování filtrování kurzů na stránce Termíny kurzů."""
    page.goto("https://engeto.cz/terminy/")

    # Preventivní opatřeby, kdyby se objevily cookies
    try:
        cookie_btn = page.locator("#cookiescript_accept")
        if cookie_btn.is_visible():
            cookie_btn.click()
    except:
        pass

    # Najdeme filtr
    filter_box = page.locator(".block-dates-filter__desktop")
    expect(filter_box).to_be_visible()

    # Zaškrtneme technologie: Testování softwaru + Python
    checkbox_testing = filter_box.locator("#technology-testovani-softwaru")
    expect(checkbox_testing).to_be_visible()
    checkbox_testing.check()

    checkbox_python = filter_box.locator("#technology-python")
    expect(checkbox_python).to_be_visible()
    checkbox_python.check()

    # Zaškrtneme délku kurzu: Dlouhodobé
    checkbox_long = filter_box.locator("#type-dlouhodobe")
    expect(checkbox_long).to_be_visible()
    checkbox_long.check()

    # Ověření kurzů
    h3_locator = page.locator(".dates-filter-product h3.title")
    h3_list = h3_locator.all()

    for h3 in h3_list:
        if h3.is_visible():
            text = h3.inner_text()
            assert "Testing" in text or "Python" in text, f"Kurz neobsahuje 'Testing' ani 'Python': {text}"