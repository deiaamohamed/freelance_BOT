import requests
from bs4 import BeautifulSoup
import time
from config import REQUEST_HEADERS
from .utils import get_selenium_driver

def scrape_mostaql():
    url = "https://mostaql.com/projects"
    jobs = []
    
    try:
        response = requests.get(url, headers=REQUEST_HEADERS, timeout=10)
        if response.status_code == 200:
            jobs = parse_mostaql_html(response.text)
        else:
            print(f"Mostaql requests failed (Status {response.status_code}). Switching to Selenium...")
            jobs = scrape_mostaql_selenium(url)
    except Exception as e:
        print(f"Mostaql requests error: {e}. Switching to Selenium...")
        jobs = scrape_mostaql_selenium(url)
        
    return jobs

def parse_mostaql_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    jobs = []
    
    # Mostaql structure:
    # tr.project-row
    
    items = soup.select('tr.project-row, div.project-row')
    
    for item in items:
        try:
            title_elem = item.select_one('a.project-title, h2 a')
            if not title_elem:
                continue
                
            title = title_elem.text.strip()
            link = title_elem['href']
            
            if not link.startswith('http'):
                link = f"https://mostaql.com{link}"
                
            # ID
            # https://mostaql.com/project/123456-title
            job_id = link.split('/')[-1].split('-')[0]
            
            # Description
            desc_elem = item.select_one('.project-brief, span[Data-toggle="tooltip"]') # Verify exact class
            description = desc_elem.text.strip() if desc_elem else title
            
            # Category
            cat_elem = item.select_one('.project-category') # Verify
            category = cat_elem.text.strip() if cat_elem else "General"
            
            # Date
            time_elem = item.select_one('time')
            posted_at = time_elem['datetime'] if time_elem and 'datetime' in time_elem.attrs else "Now"

            jobs.append({
                "id": job_id,
                "title": title,
                "description": description,
                "category": category,
                "url": link,
                "posted_at": posted_at,
                "website": "Mostaql"
            })
        except Exception as e:
            print(f"Error parsing Mostaql item: {e}")
    
    return jobs

def scrape_mostaql_selenium(url):
    driver = get_selenium_driver()
    if not driver:
        return []
    
    jobs = []
    try:
        driver.get(url)
        time.sleep(5) 
        html = driver.page_source
        jobs = parse_mostaql_html(html)
    except Exception as e:
        print(f"Mostaql Selenium error: {e}")
    finally:
        driver.quit()
        
    return jobs
