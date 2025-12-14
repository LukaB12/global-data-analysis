import requests
import pandas as pd
from bs4 import BeautifulSoup
import os


url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"



data = []

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

response = requests.get(url, headers=headers)

html_content = response.text
soup = BeautifulSoup(html_content, 'html.parser')

table = soup.find('table', class_= 'wikitable')

if table:
    rows = table.find_all('tr')

    for row in rows[1:]:
        cols = row.find_all(['td'])

        if len(cols) >= 6:
            country_element = cols[1].find('a')
            country_name = country_element.text.strip() if country_element else cols[0].text.strip()

            population = cols[1].text.strip().replace(',', '')
            percentage = cols[2].text.strip().replace('%', '')
            date = cols[3].text.strip().replace(',', '')

            source = cols[4].text.strip()

            data.append({
                'Country': country_name,
                'Population' : population,
                'People % of world': percentage,
                'Last checked': date,
                'Source': source
            })

    if data:
        df = pd.DataFrame(data)


        for col in ['Population', 'People % of world']:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        for col in ['Last checked']:
            df[col] = pd.to_datetime(df[col], errors='coerce')

        print("\n--- Pandas DataFrame created ---")
        print(df.head())

        putanja_direktorijuma = '../data/raw'
        ime_fajla = 'wikipedia_population.csv'
        putanja_fajla = os.path.join(putanja_direktorijuma, ime_fajla)

        os.makedirs(putanja_direktorijuma, exist_ok=True)

        df.to_csv(putanja_fajla, index=False, encoding="utf-8-sig")

        print(f"\n✅ Data stotred in: {putanja_fajla}")

    else:
        print("Warning, data for table cannot be found.")
else:
    print("Warning: data for table isnt avaible on site.")

