import os
from playwright.sync_api import sync_playwright

def capture_prototype_snapshots():
    dest_dir = r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation"
    os.makedirs(dest_dir, exist_ok=True)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_index = os.path.join(current_dir, "..", "app", "index.html")
    app_index_uri = "file:///" + app_index.replace("\\", "/")
    
    print(f"App URI: {app_index_uri}")
    
    with sync_playwright() as p:
        print("Launching Chromium browser to capture screenshots...")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        # Load app
        print("Loading app...")
        page.goto(app_index_uri)
        page.wait_for_timeout(3000)
        
        # Snapshot 1: Welcome Screen
        welcome_path = os.path.join(dest_dir, "snapshot_welcome.png")
        page.screenshot(path=welcome_path)
        print(f"Captured Welcome Screen: {welcome_path}")
        
        # Click Query 1 (Revenue by Country)
        print("Clicking Revenue by Country query...")
        page.click("button[data-query='Show me total revenue by country for this quarter']")
        page.wait_for_timeout(7500) # Wait for animation + Chart.js load
        
        # Scroll down slightly to focus on chart + table
        page.evaluate("document.getElementById('chatArea').scrollTop = 380")
        page.wait_for_timeout(1000)
        
        # Snapshot 2: Revenue Chart & Table
        revenue_path = os.path.join(dest_dir, "snapshot_revenue.png")
        page.screenshot(path=revenue_path)
        print(f"Captured Revenue Chart: {revenue_path}")
        
        # Click Query 2 (Loss Analysis)
        print("Clicking Loss Analysis query...")
        page.click("button[data-query='Which product categories are losing money in Singapore?']")
        page.wait_for_timeout(7500)
        
        # Scroll down to focus on loss details
        page.evaluate("document.getElementById('chatArea').scrollTop = 1600")
        page.wait_for_timeout(1000)
        
        # Snapshot 3: Loss Analysis table + recommendations
        loss_path = os.path.join(dest_dir, "snapshot_losses.png")
        page.screenshot(path=loss_path)
        print(f"Captured Loss Analysis: {loss_path}")
        
        browser.close()
        print("Successfully captured all 3 live prototype snapshots!")

if __name__ == "__main__":
    capture_prototype_snapshots()
