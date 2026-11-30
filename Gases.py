import csv
import pandas as pd

source_gas_concentrations = {

    "CO2": (
        "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_gl.csv",
            "ppm",
    ),
    "CH4": (
        "https://gml.noaa.gov/webdata/ccgg/trends/ch4/ch4_mm_gl.csv",
            "ppb",
    ),
    "N2O": (
        "https://gml.noaa.gov/webdata/ccgg/trends/n2o/n2o_mm_gl.csv",
            "ppb",
    ),
    "SF6": (
        "https://gml.noaa.gov/webdata/ccgg/trends/sf6/sf6_mm_gl.csv",
            "ppt",
    ),

}

# option 1 - extract all data at once

def extract_data_from_url(sources): 

    """Download NOAA global monthly mean records for four greenhouse gases."""
    dict_for_tables = {}

    for gas, (link, unit) in sources.items():
        try:
            data = pd.read_csv(link, comment = "#")
            dict_for_tables[gas] = data
        except Exception as e:
            print(f"The download for {gas} didnt work")
            print(e)

    return dict_for_tables


# option 2 - first to choose a gas, then extract

gas = select_from_dictionary(source_gas_concentrations) gives a key like "CO2".
link, unit = source_gas_concentrations[gas]


def load_gas_data(link):
    """Download one NOAA monthly mean file and return it as a DataFrame."""
    try:
        data_gas = pd.read_csv(link, comment="#")
        return data_gas
    except Exception as e:
        print("The download didn't work")
        print(e)
        return None
        





   