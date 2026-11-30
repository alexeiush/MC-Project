import csv
import pandas as pd


cities = {
    "Vienna":    (48.21, 16.37),
    "Graz":      (47.07, 15.44),
    "Linz":      (48.31, 14.29),
    "Salzburg":  (47.81, 13.04),
    "Innsbruck": (47.26, 11.39),
}

for number, city in enumerate(cities.keys(), start=1):
    print(f"{number}. {city}")

while True:
    try:
        city_choice = int(input("Select a city by entering the corresponding number: "))
        if 1 <= city_choice <= len(cities):
            selected_city = list(cities.keys())[city_choice - 1]
            break
        else:
            print("Invalid choice. Please select a valid number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

import datetime

current_year = datetime.date.today().year

while True:
    try:
        start_year = int(input("Enter the start year (e.g., 2000): "))
        if 1980 <= start_year <= current_year:
            break
        else:
            print(f"Invalid year. Please enter a year between 1980 and {current_year}.")
    except ValueError:
        print("Invalid input. Please enter a valid year.")

start_date = f"{start_year}-01-01"
end_date = str(datetime.date.today())
    
latitude, longitude = cities[selected_city]

url_temperature = f"https://archive-api.open-meteo.com/v1/archive?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min&timezone=auto&format=csv"

try:
    data_temperature = pd.read_csv(url_temperature)
    print(f"Temperature data for {selected_city} from {start_date} to {end_date} has been successfully downloaded.")
except Exception as e:
    print(f"Failed to download temperature data for {selected_city}.")

