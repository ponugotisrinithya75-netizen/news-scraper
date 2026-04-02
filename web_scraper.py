import requests
from bs4 import BeautifulSoup
import csv

url = "https://news.ycombinator.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

titles = soup.select(".titleline > a")

with open("headlines.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Link"])

    for t in titles:
        title = t.get_text()
        link = t.get("href")

        writer.writerow([title, link])

print("Headlines saved to headlines.csv")
