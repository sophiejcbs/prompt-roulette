from playwright.sync_api import sync_playwright
import json

urls = [
    "https://learnprompting.org/docs/basics/few_shot",
    "https://learnprompting.org/docs/basics/combining_techniques",
    "https://learnprompting.org/docs/advanced/thought_generation/introduction",
]

def scrape_with_playwright(urls):
    kb = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for url in urls:
            print(f"Scraping {url} ...")
            page.goto(url)
            page.wait_for_selector("article.theme-doc-markdown")  # wait for content

            # Grab article container
            article = page.query_selector("article.theme-doc-markdown")

            # Extract title
            title = article.query_selector("h1, h2")
            name = title.inner_text().strip() if title else url.split("/")[-1]

            # Extract paragraphs
            paragraphs = [p.inner_text().strip() for p in article.query_selector_all("p")]

            # Extract code examples
            examples = [pre.inner_text().strip() for pre in article.query_selector_all("pre")]

            kb_key = name.lower().replace(" ", "_")
            kb[kb_key] = {
                "name": name,
                "description": "\n".join(paragraphs),
                "examples": examples,
                "source_url": url,
            }

        browser.close()
    return kb

if __name__ == "__main__":
    kb = scrape_with_playwright(urls)
    with open("techniques.json", "w", encoding="utf-8") as f:
        json.dump(kb, f, ensure_ascii=False, indent=2)
    print("✅ Saved rendered KB")
