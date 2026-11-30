import pandas as pd
from Functions import select_from_dictionary, load_gas_data, ask_dates, load_temperature, adjust_the_date, annual_average    
from Datasources import source_gas_concentrations, cities, current_year

gas = select_from_dictionary(source_gas_concentrations)
gas_url_link, unit = source_gas_concentrations[gas]
gas_data = load_gas_data(gas_url_link)

city = select_from_dictionary(cities) 
latitude, longitude = cities[city]
start_date, end_date = ask_dates()
city_temperature_data = load_temperature(latitude, longitude, start_date, end_date)

city_temperature_data = adjust_the_date(city_temperature_data, "time")

print(city_temperature_data.head())
print(gas_data.head())

average_annual_temperature = annual_average(city_temperature_data, "temperature_2m_max (°C)")
average_annual_gas_concentration = annual_average(gas_data, average)



