import requests
from bs4 import BeautifulSoup

# Sakshi News URL
URL = "https://www.sakshi.com/"

# Use headers to prevent blocking
headers = {
    'User-Agent': 'Mozilla/5.0'
}

# Send GET request
response = requests.get(URL, headers=headers)

# Check if successful
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    headlines = []

    # Sakshi uses <h3 class="title"> for headlines
    for tag in soup.find_all('h3', class_='title'):
        title = tag.get_text(strip=True)
        if title:
            headlines.append(title)

    # Save headlines to file
    with open("sakshi_headlines.txt", "w", encoding="utf-8") as file:
        for i, headline in enumerate(headlines, 1):
            file.write(f"{i}. {headline}\n")

    print(f"{len(headlines)} Sakshi headlines saved to 'sakshi_headlines.txt'")

else:
    print("Failed to retrieve Sakshi News page. Status code:", response.status_code)