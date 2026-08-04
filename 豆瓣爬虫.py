import requests
from bs4 import BeautifulSoup
import csv
import time
import html

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0"
}

csv_file = open('doubantop250_movies.csv', 'w', newline='',encoding='utf-8')
csv_writer = csv.writer(csv_file)

csv_writer.writerow(['标题','导演','上映年份','国家','类型','评分'])

for start_mun in range(0, 250, 25):
    content = requests.get(f"https://movie.douban.com/top250?start={start_mun}", headers=headers)
    html_1 = content.text
    soup = BeautifulSoup(html_1, 'html.parser')
    all_items = soup.find_all('div', class_='item')

    for item in all_items:
        title = item.find('span', class_='title')
        titles = title.text

        bd = item.find('div', class_='bd')
        bd_p = bd.find("p").get_text(strip=True)
        bd_p = html.unescape(bd_p)
        start_index1 = bd_p.find("导演: ")
        if start_index1 != -1:
            director = bd_p[start_index1 + 3:]
        if '主' in director:
            directors_1 = director.split('主')
        else:
            directors_1 = director.split('...')
        directors = directors_1[0]

        start_index2 = bd_p.find("...")
        if start_index2 != -1:
            pub_time_total = bd_p[start_index2 + 3:]
        pub_time = pub_time_total.split("/")[0]

        style = bd_p.split("/")[-1]

        country = bd_p.split("/")[-2]

        star = item.find('span',class_='rating_num').get_text(strip=True)

        csv_writer.writerow([titles,directors,pub_time,country,style,star])

    time.sleep(1)

csv_file.close()

