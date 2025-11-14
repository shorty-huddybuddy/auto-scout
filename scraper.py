# scraper.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import database # Import our database module

def run_scraper():
    # --- 1. Initialize the database ---
    database.init_db()
    print("Database initialized.")

    # --- 2. Define Target & Keywords ---
    
    # [!!! IMPORTANT !!!]
    # You MUST change this URL to your target job board.
    # This example will NOT work unless you find a real,
    # simple, static HTML job site.
    URL = "https://job-boards.greenhouse.io/remotecom"
    
    KEYWORDS = ['SDE', 'Backend', 'Software Engineer', 'Developer', 'Python']
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    # --- 3. Perform Scrape ---
    try:
        response = requests.get(URL, headers=headers)
        response.raise_for_status() # Check for bad responses (404, 500)
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Try a site-specific selector first (update these if you have
        # exact selectors for your target site). If that fails, fall
        # back to scanning all anchors for keyword matches which works
        # well on Greenhouse-style job pages.
        job_listings = soup.find_all('div', class_='job-posting')

        new_jobs_found = 0

        if job_listings:
            print(f"Found {len(job_listings)} total listings. Filtering...")
            for job in job_listings:
                # Update these selectors to match the site you're scraping
                title_element = job.find('h2', class_='job-title')
                company_element = job.find('span', class_='company-name')
                link_element = job.find('a', class_='job-link')

                if title_element and link_element:
                    title = title_element.get_text(strip=True)
                    company = company_element.get_text(strip=True) if company_element else "N/A"
                    link = link_element.get('href')
                    link = urljoin(URL, link)

                    if any(keyword.lower() in title.lower() for keyword in KEYWORDS):
                        print(f"  -> Match found: {title}")
                        database.add_job(title, company, link)
                        new_jobs_found += 1
        else:
            # Fallback: scan all anchors and look for titles that match keywords.
            print("No job listings found using specific selectors. Scanning anchors for keyword matches...")
            anchors = soup.find_all('a', href=True)
            for a in anchors:
                title = a.get_text(strip=True)
                href = a.get('href')
                if not title or not href:
                    continue

                if any(keyword.lower() in title.lower() for keyword in KEYWORDS):
                    link = urljoin(URL, href)
                    company = "N/A"
                    print(f"  -> Match found (anchor): {title}")
                    database.add_job(title, company, link)
                    new_jobs_found += 1

        print(f"Scraping complete. Added {new_jobs_found} new jobs.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

# This makes the script runnable
if __name__ == "__main__":
    run_scraper()