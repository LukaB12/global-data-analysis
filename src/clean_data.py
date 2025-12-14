import pandas as pd

pop = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/raw/wikipedia_population.csv")
gdp = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/raw/wikipedia_gdp.csv")
area = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/raw/wikipedia_country_area.csv")





#Population cleaning
pop["Source"] = pop["Source"].str.replace(r"\[.*?\]", "", regex=True)
pop= pop.fillna({"Last checked": 0})


#Area cleaning
area.loc[area["Country"] == "United States", "Area"] = 9525067
area.loc[area["Country"]=="United States", "Land area"] = 9147593
area.loc[area["Country"]=="United States", "Water area"] = 377424
area.loc[area["Country"]=="United States", "% of water area"] = 4
area.loc[area["Country"].isna(), "Country"] = "Kingdom of Denmark"
area = area.fillna({"Land area":0, "% of water area":0, "Water area":0})

#GDP
prosek = gdp[["World Bank 2024", "United Nation 2023", "IMF 2025"]].mean(axis=1)

gdp["IMF 2025"] = gdp["IMF 2025"].fillna(prosek)
gdp["World Bank 2024"] = gdp["World Bank 2024"].fillna(prosek)
gdp["United Nation 2023"] = gdp["United Nation 2023"].fillna(prosek)

globalni_prosek2025 = gdp["IMF 2025"].mean().round(2)
gdp["IMF 2025"] = gdp["IMF 2025"].fillna(globalni_prosek2025)

globalni_prosek2024 = gdp["World Bank 2024"].mean().round(2)
gdp["World Bank 2024"] = gdp["World Bank 2024"].fillna(globalni_prosek2024)

globalni_prosek2023 = gdp["United Nation 2023"].mean().round(2)
gdp["United Nation 2023"] = gdp["United Nation 2023"].fillna(globalni_prosek2023)


pop.to_csv(
    "C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_population.csv",

    index=False,
    encoding="utf-8-sig"
)

area.to_csv(
    "C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_country_area.csv",
    index=False,
    encoding="utf-8-sig"
)

gdp.to_csv(
    "C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_gdp.csv",
    index=False,
    encoding="utf-8-sig"

)

pop = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_country_area.csv")
gdp = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_gdp.csv")
area = pd.read_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_population.csv")

master = pd.merge(pop, gdp, on="Country", how="inner")
master = pd.merge(master, area, on="Country", how="inner")
master.to_csv("C:/Users/lukab/PycharmProjects/PythonProject/data/processed/wikipedia_master.csv")