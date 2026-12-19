import streamlit as st
import pandas as pd
import plotly.express as px
import math
import logging
from app_logging import inicialization_logging
from Subpages.Resources_ui_objects import render_warning_info
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from plotly.graph_objects import Figure
from pandas.io.formats.style import Styler
from sqlalchemy import Engine
from Subpages.Data.F7_input_data import EXTRA_SERVICE_PRICE

# ===== Inicialization for logging =====
inicialization_logging()

# ===== DB related function =====
def create_offer_number(engine: Engine) -> str:

    # Having sequence set in DB for concurrency of users
    query = f"""SELECT nextval('function7.offer_id_sequence')"""

    df_query_result = pd.read_sql(query, engine)

    # 'nextval' is the name of column pulled from DB using sequence
    query_result = df_query_result['nextval'].iloc[0]

    # Return STR
    return f"F7-{query_result}"

# ===== API =====
def data_parsing_api(data_json: dict) -> tuple[float, float]:
    
    try:
        usd_to_czk_rate = round(data_json['data']['CZK'], 2)
        usd_to_eur_rate = round(data_json['data']['EUR'], 2)

        logging.info(f"F7 - Parsing API: freecurrencyapi.com - SUCCESS")

        return  usd_to_czk_rate, usd_to_eur_rate


    except Exception as e:
        logging.error(f"F7 - Parsing API: freecurrencyapi.com - FAIL - {e}")
        
        render_warning_info("**API connection issue** - not possible to establish connection now -> temporary values will be used.")

        # MAIN - Testing rate for my documentation is 
        usd_to_czk_rate = 21.94
        usd_to_eur_rate = 0.86

        # Rate used for creation of USE CASES -> for tetsing/validation with my UCs in the documentation
        usd_to_czk_rate = 20.66
        usd_to_eur_rate = 0.85
        
        return usd_to_czk_rate, usd_to_eur_rate 


# ===== Operational functions =====
def create_df_cost_trend(currency: str, a:dict) -> pd.DataFrame:

    '''
    - Cost trend -> visualization
    - Creation of DF for UI purpose
    '''

    df = pd.DataFrame([
        {
        "Rule": x["rule_text"],
        "Impact (%)": x["impact_pct"],
        "Impact": x["cost_trend"]
        }
        for x in a[currency]
    ])

    return df


def create_list_transport(a: dict) -> list:

    list_transport = a.keys()
    list_transport = [x.capitalize() for x in list_transport]

    return list_transport


def create_df_extra_time(a: dict, list_transport: list) -> pd.DataFrame:

    list_slow = []
    list_standard = []
    list_express = []

    for transport, level in a.items():
        slow = level["slow"]["extra_time"]
        list_slow.append(slow)

        standard = level["standard"]["extra_time"]
        list_standard.append(standard)

        express = level["express"]["extra_time"]
        list_express.append(express)


    df = pd.DataFrame({
        "Transport" :list_transport,
        "Express" : list_express,
        "Standard" : list_standard ,
        "Slow" : list_slow
    })

    return df


def create_df_default_costs(a: dict, list_transport: list, currency_key: str, currency_ui: str) -> Styler:

    list_default_costs = []

    for transport, level_currency in a.items():
        price = level_currency[currency_key]["standard"]
        list_default_costs.append(price)

    df = pd.DataFrame({
        "Transport" : list_transport,
        "Default": list_default_costs,
        "Currency": currency_ui
    })


    df_styled = df.style.format({
    "Default": "{:,.2f}"
    })

    return df_styled



def determin_square_price_per_rate(price: dict, criteria: dict, currency: str, transport: str, rate_value: float) -> float:


    rounding = {
        "kc" : 0,
        "eur" : 2
    }

    transport_price = price[transport][currency]["standard"]

    criterium = criteria[currency]
    
    for criterion in criterium:
        min_value = criterion["min"]
        max_value = criterion["max"]

        if (
            (min_value is None or rate_value >= min_value)
            and
            (max_value is None or rate_value < max_value)
        ):
            
            impact_pct = criterion["impact_pct"]

            return round(transport_price + ( transport_price / 100) * impact_pct, rounding.get(currency))

        else:
            pass


def get_list_cities_if_transport_available(a:dict, country_code: str, transport: str) -> tuple[list, list]:

    list_result = []


    for item in a[country_code]:
        l3 = a[country_code][item][transport]
        
        if l3 == 'y':
            list_result.append(item)

    count = len(list_result)
    
    return list_result, count


def adjust_text_for_ui(a: list) -> list:

    output = []
    for i in a:
        if i == 'y':
            output.append('Available')
        elif i == 'n':
            output.append('No')

    return output


def create_df_transport_overview(dataset:dict, country_code: str) -> pd.DataFrame:

    list_city = []
    list_train = []
    list_air = []

    for city in dataset[country_code]:
        train = dataset[country_code][city]["train"]
        air = dataset[country_code][city]["air"]

        list_city.append(city)
        list_train.append(train)
        list_air.append(air)


    df = pd.DataFrame({
    "City" : list_city,
    "Road" : 'Available',
    "Train" : adjust_text_for_ui(list_train),
    "Airplane" : adjust_text_for_ui(list_air)
    })

    # Reset index to have nice order 0, 1, 2... after the sorting
    df = df.sort_values("City").reset_index(drop=True)

    df.index +=1

    return df

def create_df_particular_transport_overview(data_input: list, column_name: str) -> pd.DataFrame:

        df = pd.DataFrame({
        column_name : data_input
        })

        # Reset index to have nice order 0, 1, 2... after the sorting
        df = df.sort_values(column_name).reset_index(drop=True)

        df.index +=1

        return df


def get_list_cities(a: dict, country_code: str) -> tuple[list, int]:

    # list_country_az = []
    list_country = []

    for item in a[country_code]:
        list_country.append(item)
        # list_country_az.append(item)
    
    list_country.sort()
    count = len(list_country)

    return list_country, count


def get_currency_option(config_data: dict, country_code_from: str, country_code_to: str) -> list:

    '''
    Function to provide currency to offer on UI based on selected countries
    Dict mapping currency to country code
    Currency priority is for sorting of the list    
    '''

    list_currency = []

    for currency_name, currency_data in config_data.items():

        countries = currency_data["country"]


        if (
            country_code_from in countries
            or country_code_to in countries
        ):
            list_currency.append(currency_name)


    return sorted(list_currency, key=lambda x: config_data[x]["currency_priority"])
            

def get_list_available_transport_based_on_selected_cities(dataset: dict, country_code_from: str, country_code_to: str, from_city: str, to_city: str):

    air_from = dataset[country_code_from][from_city]['air']
    air_to = dataset[country_code_to][to_city]['air']

    train_from = dataset[country_code_from][from_city]['train']
    train_to = dataset[country_code_to][to_city]['train']

    # Truck is default as available in every city
    list_transport = ['Truck']

    if air_from == 'y' and air_to == 'y':
        list_transport.append('Airplane')

    if train_from == 'y' and train_to == 'y':
        list_transport.append('Train')

    priority_list = {
        "Airplane" : 3,
        "Train" : 2,
        "Truck" : 1,

    }

    return sorted(list_transport, key=lambda x: priority_list[x])


def get_price_per_square(dataset:dict, selected_currency: str, selected_transport: str) -> float:

    return dataset[selected_currency][selected_transport]


def get_price_changed_per_service_type(dataset:dict, price_input: float, transport_input: str, selected_service: str) -> float:

    '''
    Calculate new value for price per square in case that selected servise is different than STANDARD
    '''

    # Lowering of transport 'Truck' -> 'truck' (dictionary uses key lower)
    transport_input = transport_input.lower()

    if selected_service == 'Express':

        coef = dataset[transport_input]['express']['coef']
        price = price_input + (price_input * coef)


    elif selected_service == 'Slow':

        coef = dataset[transport_input]['slow']['coef']
        price = price_input - (price_input * coef)

    return price


def get_prices_extra_services(shipment_value: int, extra_service: str):     
        return shipment_value / 100 * EXTRA_SERVICE_PRICE[extra_service]


def get_extra_time_per_service_sla(dataset:dict, transport_input: str, selected_service: str) -> int:

    '''
    Lookup function to get value 
    '''

    # Lowering of transport 'Truck' -> 'truck' (dictionary uses key lower)
    transport_input = transport_input.lower()
    selected_service = selected_service.lower()

    return dataset[transport_input][selected_service]['extra_time']



def get_coordinates(dataset: dict, country: str, city: str, coordinates_type: str) -> int:
    '''
    To get coordinates saved in the main dictionary based on the input
    '''

    # Parsing to list
    coordinates_list = dataset[country][city][coordinates_type]
    coordinates_list = list(map(int, coordinates_list))

    return coordinates_list[0], coordinates_list[1]

# ===== Distance functions - supporting functions =====

def calculate_pythagoras(a:int, b: int) -> float:
    return math.sqrt(a ** 2 + b ** 2)

# ===== Distance functions =====

def L0_is_in_correction_list(from_city: str, to_city: str, correction_list_data: dict, price_square: float, unit_distance: int) -> tuple[float, float, bool]: 

    '''
    Function checks against 'correction_list_datatset' if selected combination of cities is there or not. If yes -> it takes the defined distance + calculates price
    '''
        
    for item in correction_list_data:

        item1 = item['city1']
        item2 = item['city2']

        if (item1 == from_city and item2 == to_city) or (item1 == to_city and item2 == from_city):

            distance = item['distance']
            price = ((price_square/unit_distance) * distance)
            result = True

            logging.info("F7 - Distance: L0 - Correction list -> distance used")
            return distance, price, result
    
    return 0, 0, False


def get_calculation_price_distance(coordinates: dict, price_square: float, unit_distance: float) -> tuple[float, float]:
    '''
    Main function for calculating of distance between selected cities and price based on the distance
    There is multiple if/elif/else conditions based on move (within unit/horizontal/vertical/diagonal) on the map 
    It uses coeficitiens accordingly to type of move to get relevant results
    '''
    
    from_coord = coordinates["from"]
    to_coord = coordinates["to"]

    big_result_r = abs(from_coord["big_r"] - to_coord["big_r"])
    big_result_c = abs(from_coord["big_c"] - to_coord["big_c"])
    small_result_r = abs(from_coord["small_r"] - to_coord["small_r"])
    small_result_c = abs(from_coord["small_c"] - to_coord["small_c"])


    # L1
    if (big_result_r == 0 and big_result_c == 0) and (small_result_r <= 1 and small_result_c <= 1):
        logging.info("F7 - Distance: L1")

        return price_square, unit_distance


    # L2
    elif small_result_r <= 1 and small_result_c <= 1:
        logging.info("F7 - Distance: L2")

        distance = 2 * 24.15 
        price = price_square

        return price, distance

    # L3A
    elif small_result_r == 0 or small_result_c == 0:

        # L3A_R0C0
        if small_result_r == 0:
            logging.info("F7 - Distance: L3A_R0C0 - 1")

            distance = small_result_c * 31.86
            price = (distance/unit_distance) * price_square

            return price, distance
        

        elif small_result_c == 0:
            logging.info("F7 - Distance: L3A_R0C0 - 2")

            distance = small_result_r * 31.86
            price = (distance/unit_distance) * price_square

            return price, distance
        
    # L3B
    else:
        comp = small_result_r + small_result_c
                
        if comp < 8:
            logging.info("F7 - Distance: L3B - 1")

            distance = 35.5 * calculate_pythagoras(small_result_r, small_result_c)
            price = (distance/unit_distance) * price_square

            return price, distance


        elif 8 <= comp < 10:
            logging.info("F7 - Distance: L3B - 2")

            calcul = (small_result_r + small_result_c - 2)

            distance = calcul * 33.08 #musim upravit nemam testovaci vzorky

            price = (distance/unit_distance) * price_square

            return price, distance


        elif 10 <= comp < 13:
            logging.info("F7 - Distance: L3B - 3")
            
            distance = 33.2 * calculate_pythagoras(small_result_r, small_result_c)
            price = (distance/unit_distance) * price_square

            return price, distance
        
        
        elif 13 <= comp < 16:
            logging.info("F7 - Distance: L3B - 4")

            distance = 35.68 * calculate_pythagoras(small_result_r, small_result_c)
            price = (distance/unit_distance) * price_square

            return price, distance
        
        # 5 a 6 zkusím pythagorovu větu 
        elif 16 <= comp < 18:
            logging.info("F7 - Distance: L3B - 5")

            distance = 34.24 * calculate_pythagoras(small_result_r, small_result_c)
            price = (distance/unit_distance) * price_square

            return price, distance
        

        elif 18 <= comp:
            logging.info("F7 - Distance: L3B - 6")

            distance = 36.75 * calculate_pythagoras(small_result_r, small_result_c)
            price = (distance/unit_distance) * price_square

            return price, distance

        else:
            logging.warning("F7 - Operational function: get_calculation_price_distance() - FAIL - Undefined condition")



def get_calculation_price_distance_air(from_small_r: int, to_small_r: int, from_small_c: int,  to_small_c: int, price_square: float) -> tuple[float, float]:
    '''
    Main function for calculating of distance between selected cities and price based on the distance
    AIRPLANE
    uses diagonal move
    '''

    logging.info("F7 - Distance: L1 - AIR")

    small_r = abs(from_small_r - to_small_r)
    small_c = abs(from_small_c - to_small_c)
   
    #  26.996 is average measuring of distance
    distance = 26.996 * calculate_pythagoras(small_r, small_c)

    # note: price_square is price per kilometer for airplane (was adjusted upper in the code main.py)
    price = distance * price_square

    return price, distance


def get_calculation_delivery_time(distance: float, selected_transport: str, transport_speed: dict) -> float:

    '''
    Function for calculation of how much time is needed specific distance
    Calculation based on speed of selected trynsport type
    '''

    # Lowering: selected_transport 'Truck' but dict works with 'truck'
    selected_transport = selected_transport.lower()

    return distance / transport_speed[selected_transport]



def get_door_to_door_time_truck(dtd_values: dict, selected_dtd: str) -> tuple[float, float, float]:

        return dtd_values[selected_dtd]['truck_driving']


def get_door_to_door_time_train_airplane(dtd_values: dict, selected_dtd: str) -> tuple[float, float, float]:

        if selected_dtd == "No" or selected_dtd == "Within city":
            return  0, 0, 0

        else:
            transfer_time = dtd_values['transfer']
            truck_time = dtd_values[selected_dtd]['truck_driving']
            overall_time = transfer_time + truck_time

            return overall_time, transfer_time, truck_time


def get_door_to_door_cost_and_distance(dtd_values: dict, selected_dtd: str, currency: str, selected_transport: str) -> tuple[float, float]:

    selected_transport = selected_transport.lower()

    dtd_price = dtd_values[selected_dtd]['price'][selected_transport][currency]
    dtd_distance = dtd_values[selected_dtd]['distance']

    return dtd_price, dtd_distance

# ===== Functions change of variable interpretation =====

def format_transport_value(transport_options: list, transport_name: str, value_input: float, round_to: int) -> float | str:

    if transport_name in transport_options:
        return round(value_input, round_to)

    else:
        return 'n/a'


def format_transport_value_using_zero(transport_options: list, transport_name: str, value_input: float, round_to: int) -> float | int:
    '''
    Formatting using '0' if transport not in list
    For CHART purposes -> Chart works with 0
    '''

    if transport_name in transport_options:
        return round(value_input, round_to)

    else:
        return 0

# ===== Mandatory breaks for Truck =====

def one_shift(time_journey):

    num_break = time_journey / 4.5    #mandatory break 
    
    if num_break <= 1:
        # 0 breaks needed -> 0.0 hour of break time
        result = 0
        return result
        
    elif 1 <= num_break <= 2:
        # 1 break needed -> 0.75 hour (45 minutues break after 4.5 hour of driving)
        result = 0.75
        return result


def get_calculation_time_break(time_journey: float):

    '''
    Function to calculate mandatory breaks for Truck driver
    Hours are set based on law
    '''

    # max 9 hours of driving a day 
    if time_journey <= 9:
        break_n = one_shift(time_journey)
        return break_n

    # Law alows to drive 10 hours and no longer (for journey between 9-10 hours)
    # 2 x 45 minutes break -> 1.5 hour
    if 9 < time_journey <= 10:
        break_n = 1.5
        return break_n
        
    elif time_journey > 10:

        shift_full = time_journey / 9

        # split of the number for calculation 
        y = math.modf(shift_full)
        decimal_shift = y[0]
        number_of_shifts = y[1]

        # cas v HODINACH kolik mi zaberou pauzy Z CELÝCH  9 smen
        time_breaks_h = (number_of_shifts * 45)/60  # 45 min (mandatory break)/60 => HOURS

        # Number of mandatory breaks after every 9 hours (10 hours sleep/break)
        # Example 18 hour journy -> 2x 9hour shift -> 1x 10 hour break in between
        # Example 27 hour journy -> 3x 9hour shift -> 2x 10 hour break in between
        if decimal_shift > 0.00:
            time_spent_sleep_breaks_h = (number_of_shifts) * 10

        if decimal_shift == 0.00:
            time_spent_sleep_breaks_h = (number_of_shifts - 1) * 10
            
        # All the other hours in between the "full number of 9 hours" is covered here by "decimals" of hours indicating mandatory 45 minut break aftre 4.5 hours of driving (9 hours = 1.0 -> 4.5 hours = 0.5)
        if decimal_shift < 0.5:
            decimal_break = 0
        
        if 0.5 <= decimal_shift < 1:
            decimal_break = 1
        
        if decimal_shift > 1:
            st.write("error in calculation")

        # cas v HODINACH kolik mi zaberou pauzy v rámci decimalni hodnoty (45 minut/60) = hodiny
        decimal_time_h = (decimal_break * 45)/60

        final_time_breaks = time_breaks_h + time_spent_sleep_breaks_h + decimal_time_h
        return final_time_breaks


# ===== Charts =====
def create_pie_chart(df: pd.DataFrame, title: str) -> Figure:
    
    fig_pie = px.pie(
        df, 
        names = "Result",
        values = "Number",
        title = title,
        color = "Result",
        color_discrete_map={'Available':'rgba(0, 105, 0, 0.8)','Not available':'rgba(175, 175, 175, 0.66)',}
        )
    
    fig_pie.update_traces(texttemplate="%{percent:.2%}")
    fig_pie.update_layout(showlegend = False)

    return fig_pie


def build_pie_chart(list_cities: list, list_cities_transport: list, title: str) -> Figure:

    '''
    - Function called specifically from VISUALIZATION STEPS st.plotly_chart
    - Combines multiple steps 
        - count len() of lists 
        - created DF
        - passing the DF to another function to build figures

    - this customized functions saves a need to create multiple variables in main.py and returns fig
    '''

    count_list_cities = len(list_cities)
    count_list_cities_transport = len(list_cities_transport)

    difference = count_list_cities - count_list_cities_transport

    df = pd.DataFrame({
        "Number" : [count_list_cities_transport , difference],
        "Result" : ["Available", "Not available",]
        })
    
   
    # Calling function for pie chart
    fig_pie = create_pie_chart(df, title)

    return fig_pie


# ===== UI functions ======
def ui_country_selector(city_options: dict, column, label: str, key_name: str) -> tuple[str, str]:

    country = column.radio(
        label,
        options=sorted([x.upper() for x in city_options.keys()])
    )

    country_code = country.lower()
    country_code_upper = country_code.upper()

    cities = city_options[country_code]

    city = column.selectbox(
        "City:",
        cities,
        key=key_name
    )

    return country_code, city, country_code_upper


def ui_door_to_door_selector(dtd_options: dict, selected_transport: str, key: str) -> str:

    selected_transport = selected_transport.lower()
    options = dtd_options[selected_transport]

    selected_value = st.radio(
        label=" ",
        options=options,
        index=0,
        horizontal=True,
        label_visibility= "collapsed",
        key= key
    )

    return selected_value


def display_delivery_service_radio_button(data: dict) -> str:

    sorted_data = sorted(
        data.values(),
        key=lambda item: item["ui_order"]
    )


    # Validation if no duplicates
    ui_orders = [item["ui_order"] for item in data.values()]

    if len(ui_orders) != len(set(ui_orders)):
        raise ValueError("Duplicated ui_order values in delivery service config.")


    options = [item["name"].capitalize() for item in sorted_data]
    captions = [item["ui_description"] for item in sorted_data]

    return st.radio("Delivery service:", options=options, index=1, captions=captions)


def display_extra_services_options(currency: str, transport: str) -> dict:

    # Config
    config_currecy = {
        "euro": {
            "min_value": 5_000,
            "max_value": 1_000_000
        },
        "koruna": {
            "min_value": 50_000,
            "max_value": 25_000_000
        }
    }


    # Input preparation
    disabled = True if transport == 'Airplane' else False

    min_value = config_currecy[currency]["min_value"]
    max_value = config_currecy[currency]["max_value"]

    min_value_str = f"{min_value:,}".replace(","," ")
    max_value_str = f"{max_value:,}".replace(","," ")

    HELP_TEXT = f"""
    - Type a value of your shipment. It will be used for calculation. 
    - Min value: {min_value_str} {currency}
    - Max value: {max_value_str} {currency}
    """

    # UI
    st.write("**Extra services:**")

    col1, col2, col3 = st.columns(3)

    check_insurance = col1.checkbox("Insurance extra")

    check_fragile = col2.checkbox("Fragile goods")

    check_danger = col3.checkbox("Danger goods", disabled=disabled)
    if disabled:
        col3.caption("*Not allowed in aircraft")
        check_danger = False
        

    # Default outcome 
    result = {
        "shipment_value": None, 
        "insurance": 0, 
        "fragile": 0, 
        "danger": 0,
        "check_box": {
            "insurance": check_insurance,
            "fragile": check_fragile,
            "danger": check_danger
        }
    }       
        

    # Execution calculation logic
    if any([
        check_insurance, 
        check_fragile, 
        check_danger
    ]):
        st.write("")
        shipment_value: int = st.number_input(
            label = f"Shipment value - currency: **{currency}**",
            value = None,
            placeholder = "Type shipment value",
            min_value = min_value,
            max_value = max_value,
            help = HELP_TEXT
            )
        
        if shipment_value is None:
            render_warning_info("Please provide shipment value.")

        else:
            shipment_value_str: str = f"{shipment_value:,}".replace(","," ")
            st.write(f"- Shipment value: **{shipment_value_str}** {currency}.")


            result["shipment_value"] = shipment_value

            result["insurance"] = get_prices_extra_services(shipment_value, 'insurance') if check_insurance else 0
            result["fragile"] = get_prices_extra_services(shipment_value, 'fragile') if check_fragile else 0
            result["danger"] = get_prices_extra_services(shipment_value, 'danger') if check_danger else 0

    return result


def ui_transport_offer() -> int:

    '''
    - Provide UI radio button with options 
    - Determin/retrun lookup value accroding to radio button selection
    '''

    options_dict = {
        "1 day" : 24,
        "2 days" : 48,
        "5 days" : 120,
        "7 days" : 168
    }

    options = [x for x in options_dict.keys()]

    selected_value = st.radio(
        "Customer needs to approve the transport offer till:", 
        options= options,
        horizontal = True,
        label_visibility = "collapsed",
        index = 1,
        key="key_radio_offer_approve_till"
    )

    return options_dict[selected_value], selected_value


# ===== Date time functions =====
def adjust_delivery_time(dt):

    hour = dt.hour

    # Must be firt TIME/HOURS determintaion if move to the next day or not - this was Bug (in case that first date condition and then time condition -> the it can happen that Friday  will be adjusted to Satruday and OVERALL rule is: 

    #  - Delivery Monday: 10:00 - 22:00
    #  - Delivery Tuesday - Friday : 07:00 - 22:00
    #  - Delivery Saturday & Sunday: No delivery ->  Monday: 10:00


    # First condition, TIME/HOURS. 
    # If 22:00 - 23:59 -> move to 07:00 next day
    # If 00:00 - 06:59 -> move to 07:00 same day 

    if hour >= 22:
        adjusted_dt = (dt + timedelta(days=1)).replace(hour=7, minute=0, second=0, microsecond=0)

    elif 0 <= hour < 7:
        adjusted_dt = dt.replace(hour=7, minute=0, second=0, microsecond=0)

    else:
        adjusted_dt = dt

    # Second condition. DAY 
    # If Saturday (5) -> Monday 10:00  
    # If Sunday (6) -> Monday 10:00  

    weekday = adjusted_dt.weekday()
    hour_adjusted = adjusted_dt.hour

    if weekday == 5:   
        adjusted_dt = (adjusted_dt + timedelta(days=2)).replace(hour=10, minute=0, second=0, microsecond=0)

    elif weekday == 6: 
        adjusted_dt = (adjusted_dt + timedelta(days=1)).replace(hour=10, minute=0, second=0, microsecond=0)


    # If Monday (0) 07:00 - 9:59 -> Monday 10:00  
    elif weekday == 0:
        if 6 < hour_adjusted < 10:
            adjusted_dt = adjusted_dt.replace(hour=10, minute=0, second=0, microsecond=0)   
        else:
            pass   
        
    else:
        pass     

    return adjusted_dt




def delivery_date_time(overall_time: float, agreed_till: int, time_physical_move: float = 0, utc_needed: bool = False):

    '''
    time_physical_move: float = 0 - this is defined due to TAB 2 where this calculation is not done in main.py because the variable is just for the MAIN transport 

    utc_needed: bool = False - Also this is for TAB 2 to retrun less variables from the function   
    '''

    # Actuall CET/CEST time}
    date_time_europe = datetime.now(ZoneInfo(f"Europe/Prague"))

    # Strings for UI purposes
    europe_date_part = date_time_europe.date()  
    europe_date_part = europe_date_part.strftime("%d-%b-%y")

    europe_time_part = date_time_europe.time()   
    europe_time_part = europe_time_part.strftime("%H:%M")


    # This is when the time will be physically moved -> including the SLA administration
    delivery_dt = date_time_europe + timedelta(hours=overall_time + agreed_till)

    # This is when the time will be physically moved -> NOT including the SLA administration
    transport_start = delivery_dt - timedelta(hours=time_physical_move)

    # Adjustment due to DTF (Data Time Frame business logic)
    delivery_dt = adjust_delivery_time(delivery_dt)


    customer_approve_till = date_time_europe + timedelta(hours=agreed_till)

    #formating for screen visualization
    delivery_dt_formated = delivery_dt.strftime("%A - %d-%b-%y by %H:%M")

    # Customer to approve till
    customer_approve_till =  date_time_europe + timedelta(hours = agreed_till)
    customer_approve_date = customer_approve_till.date() 
    customer_approve_time = customer_approve_till.time() 

    customer_approve_date = customer_approve_date.strftime("%d-%b-%y")
    customer_approve_time = customer_approve_time.strftime("%H:%M")

    # This is to avaoid to create variables in case of not needed (TAB 2 values)
    if utc_needed == False:
        return delivery_dt, delivery_dt_formated, date_time_europe, europe_date_part, europe_time_part, customer_approve_date, customer_approve_time

    else:
        # UTC time for DB purposes
        delivery_dt_utc = delivery_dt.astimezone(timezone.utc)
        customer_approve_till_utc = customer_approve_till.astimezone(timezone.utc)
        created_at_utc = date_time_europe.astimezone(timezone.utc)
        transport_start_utc = transport_start.astimezone(timezone.utc)

        return delivery_dt, delivery_dt_formated, date_time_europe, europe_date_part, europe_time_part, customer_approve_date, customer_approve_time, delivery_dt_utc, customer_approve_till_utc, created_at_utc, transport_start_utc



# Date time function  -> to determin time CET or CEST
def determin_cet_cest(delivery_dt):

    offset_delivery = delivery_dt.replace(tzinfo = ZoneInfo("Europe/Prague"))
    offset_hours = int(offset_delivery.utcoffset().total_seconds() / 3600)

    if offset_hours == 1:
        cet_cest = 'CET'

    elif offset_hours == 2:
        cet_cest = 'CEST'

    else:
        cet_cest = ''

    return cet_cest

# ===== Validations =====
def input_validation(from_city: str, to_city: str):
    if from_city == to_city:
        render_warning_info("**City input issue** - city **From** and **To** is the same.")
        st.stop()
    
    else:
        pass


def input_validation_shipment_value(data: dict):
    if any(data.values()):
        render_warning_info("**Missing shipment value** - please go up and provide.")
        st.stop() 
