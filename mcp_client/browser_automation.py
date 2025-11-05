#!/usr/bin/env python3
"""
MCP Client with Playwright Browser Automation
Searches for latest AI news on DuckDuckGo
"""

from playwright.sync_api import sync_playwright
import time

def search_ai_news():
    """
    Use Playwright to open DuckDuckGo and search for latest AI news
    """
    with sync_playwright() as p:
        # Launch Chrome browser (headless=False to see the browser)
        print("🚀 Launching Chrome browser...")
        browser = p.chromium.launch(
            headless=False,
            channel="chrome"  # Use installed Chrome instead of Chromium
        )
        
        # Create a new page with a realistic user agent
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        page = context.new_page()
        
        # Navigate to DuckDuckGo
        print("🌐 Navigating to DuckDuckGo...")
        page.goto("https://duckduckgo.com")
        
        # Wait for the search box to be visible
        page.wait_for_selector('input[name="q"]', timeout=5000)
        
        # Type the search query
        print("🔍 Searching for 'latest AI news'...")
        search_box = page.locator('input[name="q"]')
        search_box.fill("latest AI news")
        time.sleep(0.5)  # Small delay to simulate human typing
        
        # Press Enter to search
        search_box.press("Enter")
        
        # Wait for results to load
        print("⏳ Waiting for search results...")
        time.sleep(2)
        
        # Wait for search results container
        try:
            page.wait_for_selector('[data-testid="result"]', timeout=10000)
        except Exception as e:
            print(f"⚠️  Timeout waiting for results: {e}")
        
        # Get the search results
        print("\n📰 Top AI News Results:\n")
        
        try:
            # DuckDuckGo search result selector
            results = page.locator('[data-testid="result"]').all()[:7]
            
            if results:
                found_count = 0
                for result in results:
                    try:
                        # Extract title and URL from DuckDuckGo results
                        title_elem = result.locator('h2')
                        link_elem = result.locator('h2 a').first
                        
                        if title_elem.count() > 0 and link_elem.count() > 0:
                            title = title_elem.inner_text().strip()
                            url = link_elem.get_attribute('href')
                            
                            if title and url:
                                found_count += 1
                                print(f"{found_count}. {title}")
                                print(f"   URL: {url}\n")
                    except Exception as e:
                        continue
                
                if found_count == 0:
                    print("⚠️  No results could be extracted from found elements")
            else:
                print("⚠️  Could not find search results")
        except Exception as e:
            print(f"❌ Error extracting results: {e}")
        
        # Keep browser open for a few seconds to see results
        print("✅ Search completed! Browser will close in 5 seconds...")
        time.sleep(5)
        
        # Close browser
        context.close()
        browser.close()
        print("🏁 Browser closed.")

if __name__ == "__main__":
    print("=" * 60)
    print("MCP Client - Browser Automation with Playwright")
    print("Searching DuckDuckGo for Latest AI News")
    print("=" * 60 + "\n")
    
    try:
        search_ai_news()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nNote: If Playwright browsers are not installed, run:")
        print("  uv run playwright install")

