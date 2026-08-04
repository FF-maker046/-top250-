import requests
from bs4 import BeautifulSoup
from pandas.core.interchange.from_dataframe import primitive_column_to_ndarray

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0"
}
for start_mun in range(0,250,25):
    content = requests.get(f"https://movie.douban.com/top250?start={start_mun}",headers=headers)
    html = content.text
    soup = BeautifulSoup(html, 'html.parser')
    all_title = soup.find_all('span', attrs={'class': 'title'})
    for title in all_title:
        if "/" not in title.text:
            print(title.string)