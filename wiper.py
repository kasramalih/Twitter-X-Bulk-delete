import json
import time
import random
from playwright.sync_api import sync_playwright

def load_archive(filepath):
    with open(filepath, 'r') as file:
        return json.load(file)

def delete_tweets():
    tweets_data = load_archive('tweets.json')
    
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir="./x_session",
            executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            headless=False, # Change to True once authentication is confirmed
            args=[
                "--disable-blink-features=AutomationControlled",
                "--start-maximized"
            ],
            ignore_default_args=["--enable-automation"]
        )
        page = browser.pages[0] if browser.pages else browser.new_page()

        print("If not logged in, authenticate in the browser now.")
        input("Press Enter in this terminal once you are logged into X...")

        for entry in tweets_data:
            tweet_id = entry['tweet']['id']
            url = f"https://x.com/i/web/status/{tweet_id}"
            
            try:
                page.goto(url, wait_until="domcontentloaded")
                page.wait_for_timeout(2000) 

                # Isolate the specific tweet's article by searching for its ID within the links
                tweet_article = page.locator(f'article:has(a[href*="{tweet_id}"])').first
                
                # Locate the 'More' menu exclusively within that specific article
                menu_button = tweet_article.locator('[data-testid="caret"]')

                if not menu_button.is_visible():
                    print(f"Skipped {tweet_id}: Cannot locate menu (likely deleted or inaccessible).")
                    continue
                
                menu_button.click()
                page.wait_for_timeout(1000)

                # Attempt to find the Delete button
                delete_button = page.locator('span:has-text("Delete")').first
                if not delete_button.is_visible():
                    print(f"Skipped {tweet_id}: No delete option found (may be a retweet).")
                    continue

                delete_button.click()
                page.wait_for_timeout(1000)

                # Confirm deletion
                page.locator('[data-testid="confirmationSheetConfirm"]').click()
                print(f"Deleted: {tweet_id}")
                
                time.sleep(random.uniform(4.5, 9.2))

            except Exception as e:
                print(f"Failed to delete {tweet_id}: {e}")
                continue
                
        browser.close()

if __name__ == "__main__":
    delete_tweets()