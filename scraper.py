from playwright.sync_api import sync_playwright
import json

all_data = {
    "entertainment_news": [],
    "cartoon_of_the_day": []
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto("https://ekantipur.com/entertainment", wait_until="domcontentloaded")
    
    author = page.locator("div.author-name a").all_text_contents()
    title = page.locator("h2 a").all_text_contents()
    image = page.locator("div.category-image img")
    
    image_url = []
    for i in range(image.count()):
        el = image.nth(i)
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(200)  
        src = el.get_attribute("data-src") or el.get_attribute("src")
        image_url.append(src)
    
    for a, t, img in zip(author, title, image_url):
        all_data['entertainment_news'].append({
            "author": a.strip(),
            "title": t.strip(),
            "image_url": img
        })

    page.goto("https://kathmandupost.com/cartoon", wait_until="domcontentloaded")
    
    
    title_kp = page.locator("article.article-image> a> h3").all_text_contents()
    image_kp = page.locator(" article.article-image div.image.image-sm.image-220.pull-right img")
    author_kp = page.locator(" article.article-image span.article-author a").all_text_contents()
    
    image_url_kp = []
    for i in range(image_kp.count()):
        el = image_kp.nth(i)
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(200)  
        src = el.get_attribute("data-src") or el.get_attribute("src")
        image_url_kp.append(src)
    
    for a, t, img in zip(author_kp, title_kp, image_url_kp):
        all_data['cartoon_of_the_day'].append({
            "author": a.strip(),
            "title": t.strip(),
            "image_url": img
        })
    
    browser.close()

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, indent=4, ensure_ascii=False)