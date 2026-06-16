import requests
from bs4 import BeautifulSoup

url = "https://www.wikipedia.org/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.text
    print(f"Title: {title}")

    links = soup.find_all("a")

    for link in links:
        print("Text:", link.text.strip())
        print("Link:", link.get("href"))
        print("-" * 50)

else:
    print("Failed to fetch the webpage.")