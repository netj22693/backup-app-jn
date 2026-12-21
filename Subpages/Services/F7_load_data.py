import pandas as pd
from Subpages.Data.F7_input_data import DATASET_CITIES

def get_list_cities(
    data: dict,
    country_code: str,
    conditional_availability: bool = False, 
    transport: str | None = None
    ) -> dict[list, int]:

    list_country = []

    for key, value in data[country_code].items():

      if not conditional_availability:
        list_country.append(key)
        outcome_name = "count"

      else:
        if value[transport] == "y":
          list_country.append(key)

        outcome_name = "available"

    list_country.sort()
    
    return {
        "list": list_country,
        outcome_name : len(list_country)
    }

def extend_by_truck(data: dict) -> dict:

    '''
    - Extension of the original data set
    - Applicable for business logic: Truck is available in every city
    '''

    for key, value in data.items():
        cities = value["cities"]["list"]
        count = value["cities"]["count"]

        data[key]["transport"]["truck"] = {
            "list": cities.copy(),
            "available": count
        }

    return data


def create_data_cities_and_transport(country_codes: list) -> dict:

    result = {"country": {}}

    for country in country_codes:
        result["country"][country] = {
        "cities": get_list_cities(DATASET_CITIES, country),
        "transport": {
            "airplane": get_list_cities(DATASET_CITIES, country, True, "air"),
            "train": get_list_cities(DATASET_CITIES, country, True, "train")
        }
    }

    result["country"] = extend_by_truck(result["country"])

    return result
      

def calculate_transport_availability(data: dict) -> dict:

    for key, value in data["country"].items():
        count_cities_per_country = value["cities"]["count"] 

        for transport, sub_values in value["transport"].items():
            count_cities_per_transport = sub_values["available"]

            data["country"][key]["transport"][transport]["not_available"] = count_cities_per_country - count_cities_per_transport

    return data


def create_list_transport(data: dict) -> list:

    list_transport = []

    for item in data.values():
        keys = item["transport"].keys()
        for transport in keys:
            list_transport.append(transport)

    list_transport = list(set(list_transport))
    list_transport.sort()

    return list_transport


def create_country_city_summary(data: dict) -> dict:

    result = {}

    for country, item in data.items():
        countries: list = item["cities"]["list"]
        result[country] = countries

    return result
       
   

def create_df_availabilibilty_per_transport(data: dict, list_transport: list) -> dict:

    # 1) Creation of middle dictionary having transport -> available/notavailable lists/arrays od values

    mid_result = {}
    # loop into list
    for transport in list_transport:
  
        for value in data.values():
            transport_object = value["transport"]

            for key, item in transport_object.items():
                if key == transport:
                    mid_result.setdefault(transport, {}).setdefault("available", []).append(item["available"])
                    mid_result.setdefault(transport, {}).setdefault("not_available", []).append(item["not_available"])


    # 2) Sum of the lists/arrays 
    result = {}
    for key, value in mid_result.items():
        result.setdefault(key, {}).setdefault("Available", sum(value["available"]))
        result.setdefault(key, {}).setdefault("Not available", sum(value["not_available"]))


    # 3) Transformation into DFs appended to dictionary
    df_outcome = {}
    for_df = {}

    for key, value in result.items():
        for sub_key, sub_value in value.items():
            for_df.setdefault("Number", []).append(sub_value)
            for_df.setdefault("Result", []).append(sub_key)

        df = pd.DataFrame(for_df)
        df_outcome[key] = df

    # Deleting the records from the loop when it is appended to final_outcome
    # The loop continues with next key
    for_df = {}  


    final_outcome = {}
    final_outcome.setdefault("df", df_outcome)
    final_outcome.setdefault("values", result)

    return final_outcome


def create_df_availabilibilty_per_transport_per_country(data: dict, list_transport: list) -> dict:

    # Creation of summary dict to be transfered to DF
    result = {}

    for country, value in data.items():
        transport_object = value["transport"]

        for transport in list_transport:

            result.setdefault(country, {}) \
            .setdefault(transport, {}) \
            .setdefault("Available", transport_object[transport]["available"])

            result.setdefault(country, {}) \
            .setdefault(transport, {}) \
            .setdefault("Not available", transport_object[transport]["not_available"])


    # Transformation into DFs appended to dictionary
    df_outcome = {}
    for_df = {}

    for country, value in result.items():
        for transport, transport_object in value.items():
            for sub_key, sub_value in transport_object.items(): 
                for_df.setdefault("Number", []).append(sub_value)
                for_df.setdefault("Result", []).append(sub_key)

            df = pd.DataFrame(for_df)
            df_outcome.setdefault(country, {}).setdefault(transport, df)

            # Deleting the records from the loop when it is appended to final_outcome
            # The loop continues with next key
            for_df = {}  

    return df_outcome



def calculate_sum_cities(data: dict) -> int:

    result = []

    for value in data.values():     
        result.append(value["cities"]["count"])

    return sum(result)



def load_city_and_transport_data() -> dict:

    list_country: list = sorted((list(DATASET_CITIES.keys())))

    city_and_transport: dict = create_data_cities_and_transport(list_country)

    city_and_transport: dict = calculate_transport_availability(city_and_transport)

    list_transport: list = create_list_transport(city_and_transport["country"])

    dict_df: dict = create_df_availabilibilty_per_transport(
        city_and_transport["country"],
        list_transport
    )

    dict_df_per_country: dict = create_df_availabilibilty_per_transport_per_country(
        city_and_transport["country"],
        list_transport
    )

    country_city: dict = create_country_city_summary(city_and_transport["country"])

    sum_city: int = calculate_sum_cities(city_and_transport["country"])

    # Appending as a last step 
    city_and_transport["country_list"] = list_country
    city_and_transport["country_city_list"] = country_city
    city_and_transport["sum_city"] = sum_city
    city_and_transport["transport_list"] = list_transport 
    city_and_transport["transport_summary"] = dict_df
    city_and_transport["transport_summary_per_country"] = dict_df_per_country

    return city_and_transport