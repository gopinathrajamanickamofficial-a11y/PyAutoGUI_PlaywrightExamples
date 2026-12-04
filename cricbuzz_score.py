#playwright to launch the browser and get the score of the match
from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")

    SELECTOR = r"body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark.wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper > div.w-full.mb-\[5px\].wb\:block.hidden > div.w-full.text-white.bg-cbGrnCyn.dark\:bg-cbHdrBkgDark.flex.justify-between.items-center.px-3.h-12.relative > div:nth-child(2) > a"
    page.wait_for_selector(SELECTOR)   
    #click on Live Cricket Score 
    page.locator(SELECTOR).click()
    page.wait_for_load_state()
    #selector for score
    SELECTOR = "main a > div.flex.flex-col.my-2 > div:nth-child(1) > span"
    page.wait_for_selector(SELECTOR)   
    # Add code to extract the score
    score = page.locator(SELECTOR).first.inner_text()
    print(score)
    #take screenshot of the score
    page.screenshot(path="score.png")   
    browser.close()