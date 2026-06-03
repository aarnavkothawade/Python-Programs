import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to reach the website.")
        return

    soup  = BeautifulSoup(response.text, "html.parser")
    title = soup.find("title")

    print("Page Title:")
    print(title.text)
    print("-" * 40)

    # Scrape all headings
    headings = soup.find_all("h1")
    print("Main Headings Found:")
    for i, heading in enumerate(headings, 1):
        print(f"{i}. {heading.text.strip()}")

    # Scrape all links
    links = soup.find_all("a")
    print("\nLinks Found:")
    for i, link in enumerate(links[:5], 1):
        print(f"{i}. {link.text.strip()} --> {link.get('href')}")

# Run scraper
scrape_website("https://example.com")