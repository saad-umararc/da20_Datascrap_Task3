from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)
    page = browser.new_page()
    page.goto("https://books.toscrape.com/")
    page.wait_for_timeout(2000)
    titles = page.query_selector_all("h3 a")


    for title in titles :
        print(f"Book Title : {title.text_content()}")
        


