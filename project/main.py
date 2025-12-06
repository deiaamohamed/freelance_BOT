import schedule
import time
import sys
import threading
import logging
from db.database import init_db, job_exists, save_job
from filters.keywords import is_relevant_job
from scrapers.khamsat import scrape_khamsat
from scrapers.mostaql import scrape_mostaql
from scrapers.nafezly import scrape_nafezly
from web.server import app
# from whatsapp.sender import send_whatsapp_message # Disabled

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("job_scraper.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

def job_scanner():
    logging.info("Starting job scan cycle...")
    
    all_jobs = []
    
    # Scrape all sources
    logging.info("Scraping Khamsat...")
    all_jobs.extend(scrape_khamsat())
    
    logging.info("Scraping Mostaql...")
    all_jobs.extend(scrape_mostaql())
    
    logging.info("Scraping Nafezly...")
    all_jobs.extend(scrape_nafezly())
    
    logging.info(f"Total jobs found: {len(all_jobs)}")
    
    new_jobs_count = 0
    
    for job in all_jobs:
        if not is_relevant_job(job['title'], job['description']):
            continue
            
        if job_exists(job['id']):
            continue
            
        new_jobs_count += 1
        
        logging.info(f"New relevant job found: {job['title']} ({job['url']})")
        # send_whatsapp_message(job) # Disabled
        
        # Save to DB (this assumes save_job is thread-safe or SQLite handles it, which it usually does for low concurrency)
        save_job(job)
            
    logging.info(f"Cycle completed. New jobs saved: {new_jobs_count}.")

def run_scheduler():
    logging.info("Scheduler thread started.")
    
    # Run once immediately
    job_scanner()
    
    schedule.every(5).minutes.do(job_scanner)
    
    while True:
        try:
            schedule.run_pending()
            time.sleep(1)
        except Exception as e:
            logging.error(f"Scheduler error: {e}")
            time.sleep(60)

def main():
    logging.info("Initializing Job Scraper Bot with Web Interface...")
    
    try:
        init_db()
        logging.info("Database initialized.")
    except Exception as e:
        logging.fatal(f"Failed to initialize database: {e}")
        return

    # Start Scheduler in Background Thread
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    
    # Start Web Server in Main Thread
    logging.info("Starting Web Server at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000)

if __name__ == "__main__":
    main()
