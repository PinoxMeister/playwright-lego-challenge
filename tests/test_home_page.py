from tests.pages.home_page import HomePage

def test_home_page_title(page):
    home = HomePage(page)
    home.goto()
    assert "Playwright" in home.get_header_text()
