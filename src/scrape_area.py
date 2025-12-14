import pandas as pd
import requests
from bs4 import BeautifulSoup
import os



url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_area"

data = []

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

response = requests.get(url, headers=headers)

html_content = response.text
soup = BeautifulSoup(html_content, 'html.parser')

table = soup.find('table', class_= 'wikitable')

if table:
    rows = table.find_all('tr')

    for row in rows[1:]:
        cols = row.find_all('td')

        if len(cols) >= 6:
            country_element = cols[1].find('a')
            country_name = country_element.text.strip() if country_element else cols[0].text.strip()

            area = cols[2].text.strip().split('(')[0].replace(' ', '').replace(',', '')
            land = cols[3].text.strip().split('(')[0].replace(' ', '').replace(',', '')
            water = cols[4].text.strip().split('(')[0].replace(' ', '').replace(',', '')
            waterpercent = cols[5].text.strip()

            data.append({
                'Country':country_name,
                'Area':area,
                'Land area':land,
                'Water area': water,
                '% of water area': waterpercent
            })

    if data:
        df = pd.DataFrame(data)

        for col in ['Area','Land area','Water area','% of water area']:
            df[col]=pd.to_numeric(df[col], errors='coerce')

        print("\n--- Pandas DataFrame created ---")
        print(df.head())

        dir_loc = '../data/raw'
        name = 'wikipedia_country_area.csv'
        file_path = os.path.join(dir_loc, name)

        os.makedirs(dir_loc, exist_ok=True)

        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        print(f"\n✅ Data is stored here: {file_path}")

    else:
        print("Warning, data for table cannot be found.")
else:
    print("Warning: data for table isnt avaible on site.")



