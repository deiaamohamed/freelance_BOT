import requests
from bs4 import BeautifulSoup
import time
from config import REQUEST_HEADERS
from .utils import get_selenium_driver

def scrape_nafezly():
    url = "https://nafezly.com/projects"
    jobs = []
    
    try:
        response = requests.get(url, headers=REQUEST_HEADERS, timeout=10)
        if response.status_code == 200:
            jobs = parse_nafezly_html(response.text)
        else:
            print(f"Nafezly requests failed (Status {response.status_code}). Switching to Selenium...")
            jobs = scrape_nafezly_selenium(url)
    except Exception as e:
        print(f"Nafezly requests error: {e}. Switching to Selenium...")
        jobs = scrape_nafezly_selenium(url)
        
    return jobs

def parse_nafezly_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    jobs = []
    
    # Nafezly Structure (Modern Frontend)
    # Often cards 
    # .project-card? 
    
    items = soup.select('.project-card, .project-item')
    # If specific class fails, fallback to something broad
    if not items:
         items = soup.select('div[class*="project"]')

    for item in items:
        try:
            title_elem = item.select_one('a.project-title, h3 a')
            if not title_elem:
                continue
                
            title = title_elem.text.strip()
            link = title_elem['href']
            
            if not link.startswith('http'):
                link = f"https://nafezly.com{link}"
                
            # ID
            # https://nafezly.com/projects/12345
            job_id = link.split('/')[-1]
            
            desc_elem = item.select_one('.project-description, p')
            description = desc_elem.text.strip() if desc_elem else title
            
            jobs.append({
                "id": job_id,
                "title": title,
                "description": description,
                "category": "Nafezly Project",
                "url": link,
                "posted_at": "Now", # Nafezly might not show date easily on list
                "website": "Nafezly"
            })
        except Exception as e:
            # print(f"Error parsing Nafezly item: {e}") # Reduce noise
            pass
            
    return jobs

def scrape_nafezly_selenium(url):
    driver = get_selenium_driver()
    if not driver:
        return []
    
    jobs = []
    try:
        driver.get(url)
        time.sleep(5)
        html = driver.page_source
        jobs = parse_nafezly_html(html)
    except Exception as e:
        print(f"Nafezly Selenium error: {e}")
    finally:
        driver.quit()
        
    return jobs
