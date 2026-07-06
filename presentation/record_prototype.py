import os
import shutil
import time
from playwright.sync_api import sync_playwright
from moviepy import VideoFileClip

def record_demo():
    # Directories
    record_dir = "temp_recording"
    os.makedirs(record_dir, exist_ok=True)
    os.makedirs("presentation", exist_ok=True)
    
    # Path to local app index.html
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_index = os.path.join(current_dir, "..", "app", "index.html")
    app_index_uri = "file:///" + app_index.replace("\\", "/")
    
    print(f"App index URI: {app_index_uri}")
    
    with sync_playwright() as p:
        print("Launching Chromium browser...")
        browser = p.chromium.launch(headless=True)
        
        # Open context with video recording enabled
        print("Opening browser context with video recording...")
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            record_video_dir=record_dir,
            record_video_size={"width": 1920, "height": 1080}
        )
        
        page = context.new_page()
        
        # Load app
        print("Loading local web application...")
        page.goto(app_index_uri)
        page.wait_for_timeout(4000) # Wait for initial animations
        
        # 1. Action: Revenue by Country
        print("Clicking 'Revenue by Country' query chip...")
        # Select chip using text content matching
        page.click("button[data-query='Show me total revenue by country for this quarter']")
        page.wait_for_timeout(7000) # Wait for agent pipeline + charts to render
        
        # Scroll down and up to show content
        print("Scrolling page to view results...")
        page.evaluate("document.getElementById('chatArea').scrollTop = 800")
        page.wait_for_timeout(3000)
        page.evaluate("document.getElementById('chatArea').scrollTop = 0")
        page.wait_for_timeout(1000)
        
        # 2. Action: Revenue Trends
        print("Clicking 'Revenue Trends' query chip...")
        page.click("button[data-query='Show me the monthly revenue trend for the last 6 months']")
        page.wait_for_timeout(7000)
        
        # Scroll down and up
        print("Scrolling page...")
        page.evaluate("document.getElementById('chatArea').scrollTop = 1600")
        page.wait_for_timeout(3000)
        page.evaluate("document.getElementById('chatArea').scrollTop = 800")
        page.wait_for_timeout(1000)
        
        # 3. Action: Loss Analysis
        print("Clicking 'Loss Analysis' query chip...")
        page.click("button[data-query='Which product categories are losing money in Singapore?']")
        page.wait_for_timeout(7000)
        
        # Scroll down to end
        print("Scrolling page...")
        page.evaluate("document.getElementById('chatArea').scrollTop = 2500")
        page.wait_for_timeout(4000)
        
        # Done
        print("Closing context and browser...")
        context.close()
        video_path = page.video.path()
        browser.close()
        
        print(f"Recorded video saved to: {video_path}")
        
        # 4. Copy/Convert WebM video to presentation/demo_video.mp4
        output_mp4 = os.path.join(current_dir, "demo_video.mp4")
        
        try:
            print(f"Converting recorded WebM file to high-quality MP4: {output_mp4}...")
            clip = VideoFileClip(video_path)
            # Write to MP4 using standard libx264 codec
            clip.write_videofile(
                output_mp4,
                fps=24,
                codec="libx264",
                audio=False # Web recorder is silent, remove audio track
            )
            print(f"High-quality demo video created successfully: {output_mp4}")
        except Exception as e:
            print(f"Error during moviepy conversion: {e}")
            # Fallback to copy the webm directly in case moviepy fails
            fallback_webm = os.path.join(current_dir, "demo_video.webm")
            shutil.copy(video_path, fallback_webm)
            print(f"Fallback: Copied direct WebM file to {fallback_webm}")
            
    # Clean up temp recordings folder
    try:
        shutil.rmtree(record_dir)
    except:
        pass

if __name__ == "__main__":
    record_demo()
