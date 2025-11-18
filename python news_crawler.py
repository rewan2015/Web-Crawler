import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.bbc.com/news"   # يمكنكِ تغييره لأي موقع أخبار

def get_headlines(url):
    response = requests.get(url, headers={"User-Agent": "SimpleCrawler/1.0"})
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for item in soup.find_all(["h2", "h3"]):
        title = item.get_text(strip=True)
        link_tag = item.find("a")

        if link_tag and link_tag.get("href"):
            link = link_tag["href"]

            # الروابط النسبية لازم نكملها
            if link.startswith("/"):
                link = "https://www.bbc.com" + link

            headlines.append([title, link])

    return headlines


def save_to_csv(data, filename="news.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Link"])
        writer.writerows(data)

    print("تم حفظ الملف:", filename)


if __name__ == "__main__":
    data = get_headlines(URL)
    for title, link in data:
        print(f"- {title}\n  {link}\n")

    save_to_csv(data)
