import requests
from bs4 import BeautifulSoup
import time
from config import REQUEST_HEADERS
from .utils import get_selenium_driver

def scrape_khamsat():
    url = "https://khamsat.com/community/requests"
    jobs = []
    
    try:
        response = requests.get(url, headers=REQUEST_HEADERS, timeout=10)
        if response.status_code == 200:
            jobs = parse_khamsat_html(response.text)
        else:
            print(f"Khamsat requests failed (Status {response.status_code}). Switching to Selenium...")
            jobs = scrape_khamsat_selenium(url)
    except Exception as e:
        print(f"Khamsat requests error: {e}. Switching to Selenium...")
        jobs = scrape_khamsat_selenium(url)
        
    return jobs

def parse_khamsat_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    jobs = []
    
    # Note: Structure needs to be adapted to actual Khamsat HTML. 
    # Usually Khamsat community requests are in a table or list.
    # Assuming standard structure for 'Forum' or 'Community' requests.
    # We look for rows. 
    
    # Attempting to find the table or list.
    # Based on common structures, let's try finding the main container.
    # .forum_posts or table.table
    
    # Pattern: a list of items where each has a title and link.
    
    # Trying generic selectors based on observation of similar sites or previous knowledge
    # If this fails, Selenium fallback usually handles dynamic content better, 
    # but for parsing we rely on Soup.
    
    # Let's try finding all links that look like requests
    # /community/requests/ID-TITLE
    
    # More specific:
    # tr or div with class 'forum_post'
    
    items = soup.select('div.forum_post, tr.details') 
    # If specific classes are unknown, we might need to be broader or use Selenium to find elements by text.
    # But usually 'td.subject' or 'h3' keys works.
    
    if not items:
         # Fallback to broader search if specific class failed
         items = soup.select('.k_table tbody tr')

    for item in items:
        try:
            title_elem = item.select_one('a.subject, td.subject a, h3 a')
            if not title_elem:
                continue
                
            title = title_elem.text.strip()
            link = title_elem['href']
            
            if not link.startswith('http'):
                link = f"https://khamsat.com{link}"
                
            # Extract ID from URL
            # https://khamsat.com/community/requests/12345-title
            job_id = link.split('/')[-1].split('-')[0]
            
            # Description is often not on the list page, but we can try getting snippet
            # or just use title.
            # Some lists have '.content' or '.body' snippet.
            desc_elem = item.select_one('.forum_post_body, .content')
            description = desc_elem.text.strip() if desc_elem else title
            
            # Date/Time
            # span.timeago
            time_elem = item.select_one('span.timeago, .timeago')
            posted_at = time_elem['title'] if time_elem and 'title' in time_elem.attrs else "Now"

            jobs.append({
                "id": job_id,
                "title": title,
                "description": description,
                "category": "Khamsat Request",
                "url": link,
                "posted_at": posted_at,
                "website": "Khamsat"
            })
        except Exception as e:
            print(f"Error parsing Khamsat item: {e}")
            continue
            
    return jobs

def scrape_khamsat_selenium(url):
    driver = get_selenium_driver()
    if not driver:
        return []
    
    jobs = []
    try:
        driver.get(url)
        time.sleep(5) # Wait for Cloudflare/Loading
        
        # Get page source and parse with Soup (often easier than Selenium locators for everything)
        html = driver.page_source
        jobs = parse_khamsat_html(html)
        
    except Exception as e:
        print(f"Khamsat Selenium error: {e}")
    finally:
        driver.quit()
        
    return jobs
