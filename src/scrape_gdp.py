import requests
import os
from bs4 import BeautifulSoup
import pandas as pd

url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

data = []
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print(f"Warning, url isnt good {response.status_code}")
    exit()

html_content = response.text
soup = BeautifulSoup(html_content, 'html.parser')


table = soup.find('table', class_='wikitable')

if table:

    rows = table.find_all('tr')

    for row in rows[1:]:

        cols = row.find_all(['td', 'th'])

        if len(cols) >= 4:
            country_element = cols[0].find('a')
            country_name = country_element.text.strip() if country_element else cols[0].text.strip()

            gdp_1 = cols[1].text.strip().replace(',', '')
            gdp_2 = cols[2].text.strip().replace(',', '')
            gdp_3 = cols[3].text.strip().replace(',', '')

            data.append({
                'Country': country_name,
                'IMF 2025': gdp_1,
                'World Bank 2024': gdp_2,
                'United Nation 2023': gdp_3
            })


    if data:
        df = pd.DataFrame(data)
        for col in ['IMF 2025', 'World Bank 2024', 'United Nation 2023']:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        print("--- Pandas DataFrame created ---")
        print(df.head())

        putanja_direktorijuma = '../data/raw'
        putanja_fajla = os.path.join(putanja_direktorijuma, 'wikipedia_gdp.csv')

        os.makedirs(putanja_direktorijuma, exist_ok=True)

        df.to_csv(putanja_fajla, index=False, encoding="utf-8-sig")


        print("\nData stotred in 'wikipedia_gdp.csv'")

else:
    print("Warning: data for table isnt avaible on site.")