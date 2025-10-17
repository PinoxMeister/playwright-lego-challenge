class HomePage:
    def __init__(self, page):
        self.page = page
        self.header = page.locator("h1")

    def goto(self):
        self.page.goto("https://playwright.dev")

    def get_header_text(self):
        return self.header.text_content()
