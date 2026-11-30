import csv
import pandas as pd
import datetime


def select_from_dictionary(data):

    for number, key in enumerate(data, start=1):
        print(f"{number}. {key}")

    while True:
        try:
            choice = int(input("Select by entering the corresponding number: "))
            if 1 <= choice <= len(data):
                selected_key = list(data.keys())[choice - 1]
                break
            else:
                print("Invalid choice. Please select a valid number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    return selected_key

def load_gas_data(link):
    """Download one NOAA monthly mean file and return it as a DataFrame."""
    try:
        data_gas = pd.read_csv(link, comment="#")
        return data_gas
    except Exception as e:
        print("The download didn't work")
        print(e)
        return None



def ask_dates():
    """Ask for a start year (1980 to now). Return start_date and end_date as text."""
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
    return start_date, end_date


def load_temperature(latitude, longitude, start_date, end_date):
    """Download daily temperature data from Open-Meteo. Return a DataFrame, or None on failure."""
    url_temperature = (
        f"https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={latitude}&longitude={longitude}"
        f"&start_date={start_date}&end_date={end_date}"
        f"&daily=temperature_2m_max,temperature_2m_min&timezone=auto&format=csv"
    )

    try:
        data_temperature = pd.read_csv(url_temperature, skiprows=2)
        return data_temperature
    except Exception as e:
        print("Failed to download temperature data.")
        print(e)
        return None


def adjust_the_date(data, date_column):
    """ Checks whether there is a column year in the table. If not, it derives a year from the existing data format and creates new column"""
    if "year" not in data.columns:
        try:
            data["year"] = pd.to_datetime(data[date_column]).dt.year
        except Exception as e:
            print("Failed to derive year from the specified column.")
            print(e)
            return None
    return data

def annual_average(data, value_column):
    """Return a table with one row per year: the mean of value_column."""
    result = data.groupby("year")[value_column].mean().reset_index()
    return result