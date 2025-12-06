import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'project'))

from project.scrapers.khamsat import scrape_khamsat
from project.scrapers.mostaql import scrape_mostaql
from project.scrapers.nafezly import scrape_nafezly
from project.filters.keywords import is_relevant_job

def test_scrapers():
    print("Testing Scrapers...")
    
    # Khamsat
    print("\n--- Khamsat ---")
    try:
        jobs = scrape_khamsat()
        print(f"Found {len(jobs)} jobs.")
        if jobs:
            print(f"Sample: {jobs[0]}")
    except Exception as e:
        print(f"Khamsat Error: {e}")

    # Mostaql
    print("\n--- Mostaql ---")
    try:
        jobs = scrape_mostaql()
        print(f"Found {len(jobs)} jobs.")
        if jobs:
            print(f"Sample: {jobs[0]}")
    except Exception as e:
        print(f"Mostaql Error: {e}")

    # Nafezly
    print("\n--- Nafezly ---")
    try:
        jobs = scrape_nafezly()
        print(f"Found {len(jobs)} jobs.")
        if jobs:
            print(f"Sample: {jobs[0]}")
    except Exception as e:
        print(f"Nafezly Error: {e}")

def test_filters():
    print("\nTesting Filters...")
    relevant_text = "I need a php developer for my website"
    irrelevant_text = "I need a logo designer"
    
    print(f"Text: '{relevant_text}' -> Relevant? {is_relevant_job(relevant_text, '')}")
    print(f"Text: '{irrelevant_text}' -> Relevant? {is_relevant_job(irrelevant_text, '')}")

if __name__ == "__main__":
    test_filters()
    test_scrapers()
