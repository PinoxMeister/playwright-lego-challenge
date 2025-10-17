import pytest

@pytest.mark.parametrize("url", ["https://playwright.dev", "https://example.com"])
def test_visit_page(page, url):
    page.goto(url)
    assert page.title() != ""
