import time
import pandas as pd
import pandasql as ps
import streamlit as st
from typing import Literal
from datetime import datetime
from pandas.io.formats.style import Styler
from xml.etree.ElementTree import Element
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Universal.Universal_functions import singular_or_plural
from Subpages.Resources_ui_objects import render_success_info, render_warning_info, render_info_info
from Subpages.Data.F2_input_data import DF_CONFIG, F2_MAPPING_XML_TO_UI, F2_TRANSPORT_COMPANY_CONFIG


# ======= Small helper functions =======
def create_multiselect_options(df: pd.DataFrame, column_name: str) -> list:
    return sorted(df[column_name].dropna().unique().tolist())

# ======= SQL to DF ======
def run_sql_query_df(sql_query, df):

    '''
    - SQL to DF
    - Set specifically for F2 using data_table_sql created in F2 code/script
    '''

    result = ps.sqldf(sql_query, {"data_table_sql": df})
    return result


# ======= Data validation ======
def input_data_validation(
    header: float,
    detail: float,
    currency: str,
    services: bool, 
    vat_excluded: bool,
    ) -> dict[str, bool | str]:

    '''
    - Input float always 2 decimals that is set in XSD
    - round() - simple workaround
    - Float sometimes does from 100.23 -> 10.2222249 and then the validation fails, even if data input is ok
    '''

    # Text adjustment
    vat, vat_2 = (
        ("VAT excluded :material/remove_circle: - ", " - VAT excluded")
        if vat_excluded
        else ("VAT included :material/add_circle: - ", "")
    )

    services = (
        " services"
        if services
        else ""
    )

    # Validation
    result = round(header, 2) - round(detail, 2)

    if result != 0:

        TEXT = f"""
        {vat}Not Passed
        - Header: **{header:,.2f}** {currency}
        - Detail: **{detail:,.2f}** {currency}
        """

        return {
            "passed": False,
            "app_text": TEXT,
            "outcome_text": f"Sum total{services}{vat_2} - Not passed ⚠︎"
        }

    else:
        TEXT = f"""
        {vat}Passed
        """

        return {
            "passed": True,
            "app_text": TEXT,
            "outcome_text": f"Sum total{services}{vat_2} - Passed"
        }


def display_validation_result_on_ui(data: dict):

    result = data["passed"]
    text = data["app_text"]

    if result:
        render_success_info(text)
    else:
        render_warning_info(text)


def validate_country_vat_number(data: dict) -> bool:

    '''
    - Result is input for function triggering toast notification
    '''

    vat_country_code = data["vat_number"][0:2]

    if vat_country_code == data["country_code"]:
        return {
            "passed": True, 
            "warning": ""
        }

    else:
        return{
            "passed": False, 
            "warning": ":orange-badge[:material/warning:]"
        }


    
def validate_rating_score(data: dict) -> dict:

    '''
    - Set of validations
    - Resulting into dictionary having variety of combinations as the validations outcomes
    - The dictionary is used for:
        - Data search (SQL)
        - UI which based on that triggers/activates/displayes widgets 
    '''

    # Default set of structure
    result = {
        "valid": {
            "no_score_no_review": {
                "items": {},
            },
            "score_and_review": {
                "items": {},        
            },
        },
        "invalid": {
           "having_score_no_review": {
                "count_items": None,
                "passed": True,
                "sql_string": None,
                "items": {}
            },
            "score_below_one": {
                "count_items": None,
                "passed": True,
                "sql_string": None,  
                "items": {},
            }
        },
        "ui": {
            "toggle": {
                "include_items_having_zero_review_disabled": True
            }
        }
    }


    # Data extraction to variables
    item_id_list: list[int] = data["list"]["attribute"]["id"]
    score_list: list[float] = data["list"]["attribute"]["rating_score"]
    count_list: list[int] = list(map(int, data["list"]["attribute"]["rating_count"]))

    # Main loop logic validation
    for score, count, item_id  in zip(score_list, count_list, item_id_list):

        if count == 0 and score > 0:         
            result["invalid"]["having_score_no_review"]["items"][item_id]={
                "score": score, 
                "count": count
            }

        elif count > 0 and score < 1:
            result["invalid"]["score_below_one"]["items"][item_id]={
                "score": score, 
                "count": count
            }

        elif count == 0 and score == 0:
            result["valid"]["no_score_no_review"]["items"][item_id]={
                "score": score, 
                "count": count
            }

        else:
            result["valid"]["score_and_review"]["items"][item_id]={
                "score": score, 
                "count": count
            }


    # Logical conditions based on the main loop result
    has_no_score_no_review = result["valid"]["no_score_no_review"]["items"]
    has_having_score_no_review = result["invalid"]["having_score_no_review"]["items"]
    has_score_lower_than_one = result["invalid"]["score_below_one"]["items"]


    if has_no_score_no_review or has_having_score_no_review:
        result["ui"]["toggle"]["include_items_having_zero_review_disabled"] = False


    if has_having_score_no_review:
        result["invalid"]["having_score_no_review"]["count_items"] = len(has_having_score_no_review) 
        result["invalid"]["having_score_no_review"]["passed"] = False
        result["invalid"]["having_score_no_review"]["sql_string"] = ", ".join(map(str,  has_having_score_no_review.keys()))

    if has_score_lower_than_one:
        result["invalid"]["score_below_one"]["count_items"] = len(has_score_lower_than_one) 
        result["invalid"]["score_below_one"]["passed"] = False
        result["invalid"]["score_below_one"]["sql_string"] = ", ".join(map(str,  has_score_lower_than_one.keys()))
   
    return result


def validate_item_ids(item_ids: list):

    '''
    - Validation of item IDs 
    - Main data contract is defined in XSD (@id must be always unique, and between 1 to 30)
    - This function controls inconsistency of IDs
    '''

    min_id =  min(item_ids)
    max_id = max(item_ids)

    expected = set(range(1, max_id + 1))
    actual = set(item_ids)

    missing = sorted(expected - actual)

    result = {
        "ids_count": len(item_ids),
        "min": min_id,
        "max": max_id,
        "min_max": {
            "same": False,
            "passed": True
        },
        "is_min_1": {
            "passed": True
        },
        "missing": {
            "items": missing,
            "count": len(missing),
            "passed": True
        },
        "passed": True
    }

    # Condition 1
    if min_id == max_id:
        result["min_max"]["same"] = True

        if result["ids_count"] != 1:
            result["min_max"]["passed"] = False

    # Condition 2
    if min_id != 1:
        result["is_min_1"]["passed"] = False

    # Condition 3
    if missing:
        result["missing"]["passed"] = False    

    # Final validation
    if not all([
        result["min_max"]["passed"],
        result["is_min_1"]["passed"],
        result["missing"]["passed"]
    ]):
        result["passed"] = False  

    return result


def validate_payment_status(data: dict) -> dict:

    '''
    - Function validating and creating config dictionary for UI based on result of the business logic

    - The Result is input for function triggering toast notification & UI displazing icon
    '''

    # Preparation of variables
    invoice_created: datetime = data["timestamp"]["original"]
    payment_status: str = data["payment_status"]
    to_be_paid_till = data["to_be_paid_till"]


    if to_be_paid_till is not None:
        to_be_paid_till: datetime = to_be_paid_till["original"]


    # Business logic
    if payment_status == "Paid":
        if to_be_paid_till is None:
            result =  "PAID_OK"
            warning_icon = False

        else:
            if to_be_paid_till < invoice_created:      
                result = "PAID_BUT_PAYMENT_DAY_PROVIDED_OK"
                warning_icon = False

            elif  to_be_paid_till > invoice_created:
                result = "PAID_BUT_PAYMENT_DAY_PROVIDED_IN_FUTURE"
                warning_icon = True

    elif payment_status == "Pending":
        if to_be_paid_till is not None:
            if to_be_paid_till > invoice_created:
                result = "PENDING_OK"
                warning_icon = False

            else:
                result = "PENDING_PAYMENT_DAY_NOT_VALID"
                warning_icon = True

        elif to_be_paid_till is None:
            result = "PENDING_MISSING_PAYMENT_DAY"
            warning_icon = True

    else:
        raise ValueError (f"Condition for payment status: {payment_status} not defined.")

    return {
        "payment_status": payment_status,
        "validation_result": result,
        "warning_icon": warning_icon,
        "badge": ":orange-badge[:material/warning:]"
    }



def validate_sum_vat_and_without_vat(
        vat_included: float,
        vat_excluded: float,
        what_clarify: str,
        xml_element: Literal["header", "detail"],
        currency: str
        ) -> dict:

    '''
    - Input float always 2 decimals that is set in XSD
    - round() - simple workaround
    - Float sometimes does from 100.23 -> 10.2222249 and then the validation fails, even if data input is ok
    '''
    
    xml_element_capitalized = xml_element.capitalize()

    result_dict = {
        "passed": True,
        "text": None,
        "app_text": f"{xml_element_capitalized} - Passed"
    }

    # In case specifically no <additional_services> at all (allowed in XSD 0.00)
    # *(For <product> this condition never to happen - XSD allows 0.01 minimum)
    if vat_included == 0 and vat_included == 0:
        return result_dict


    result = round(vat_included, 2) - round(vat_excluded, 2)

    if result > 0:
        return result_dict

    else:
        if result < 0:
            interpretation = "is **higher** than VAT included."
    
        else:
            interpretation = "**equals** to VAT included."


        result_dict["passed"] = False
        result_dict["text"] = f"Validation (2) **not** passed. XML **{xml_element}**: Total sum of **{what_clarify}** VAT excluded {interpretation}"

        icon_1 = ":material/add_circle:"
        icon_2 = ":material/remove_circle:"

        result_dict["app_text"] = f"""
        {xml_element_capitalized} - Not Passed - VAT excluded {interpretation}
        - VAT included {icon_1} : **{vat_included}** {currency}
        - VAT excluded {icon_2} : **{vat_excluded}** {currency}
        """
       
    return result_dict


def validate_item_price_vat_without_vat(
    vat_included: list[float],
    vat_excluded: list[float],
    item_ids: list[int],
    brands: list[str],
    product_name: list[str],
    domain: str
    ) -> dict:

    '''
    - Input float always 2 decimals that is set in XSD
    - round() - simple workaround
    - Float sometimes does from 100.23 -> 10.2222249 and then the validation fails, even if data input is ok
    ''' 

    df = pd.DataFrame(columns=[
        "item_id",
        "brand",
        "product",
        f"vat_included",
        f"vat_excluded",
        f"vat_excluded_higher",
        f"vat_excluded_equal",
    ])

    # Not taken from UiConfigAndIcons (to keep it as UTF-8)
    icon = "⚠︎"

    for item_id, vat_inc, vat_exc, brand, product in zip(
        item_ids,
        vat_included,
        vat_excluded,
        brands,
        product_name
        ):

        vat_inc = round(vat_inc, 2)
        vat_exc = round(vat_exc, 2)

        if vat_inc == vat_exc:

            # If service not purchased 0.00 is valid result
            # This condition includes only values > 0
            if vat_inc > 0:
                df.loc[len(df)] = [
                    item_id,
                    brand,
                    product,
                    vat_inc,
                    vat_exc,
                    "",
                    icon
                ]

        elif vat_inc < vat_exc:
            df.loc[len(df)] = [
                item_id,
                brand,
                product,
                vat_inc,
                vat_exc,
                icon,
                ""
            ]

    result = {
        "df": df,
        "passed": True,
        "app_text": "Passed"
    }


    if not df.empty:
        number = df["item_id"].count()
        s = singular_or_plural(number)

        result["passed"] = False
        result["app_text"] = "Not passed" 
        result["toast_text"] = f"Validation (3) - **{domain}**. There is **{number} item{s}** where **VAT excluded** value is inconsistent."

    return result

# ======= Logic of F2 warning UI info ======

def get_warning_scenario(v1: bool, v2: bool) -> str:

    '''
    True = Validation passed
    False = Validation NOT passed
    ''' 

    if v1 == True and v2 == True:
        scenario = "NONE"

    elif v1 == True and v2 == False:
        scenario = "V2_ONLY"

    elif v1 == False and v2 == True:
        scenario = "V1_ONLY"
   
    elif v1 == False and v2 == False:
        scenario = "BOTH"

    return scenario


def display_warning_f2(
    scenario: str,
    expected_scenario: list[str],
    text_config: dict[str, str] | None = None
    ):

    if text_config is None:
        text_config = {}

    warning_text = {}

    if scenario in (expected_scenario):
        badge = f":orange-badge[:material/warning:]"
        result = True

        if text_config:
            for key, value in text_config.items():
                update = f":orange-badge[:material/warning: {value}]"
                warning_text[key] = update

    else:
        badge = ""
        result = False

    return badge, warning_text, result


# ===== Data mapping / config functions =====

def get_transport_company_config(name: str) -> dict:
    return F2_TRANSPORT_COMPANY_CONFIG.get(name.lower())


def f2_mapping_xml_to_ui(data: str | list[str], mapping_element: str) -> str | list:

    no_match = "Mapping value not found"

    if type(data) is str:
        return F2_MAPPING_XML_TO_UI[mapping_element].get(data, no_match)

    else: 
        mapped = []
        for item in data:
            new = F2_MAPPING_XML_TO_UI[mapping_element].get(item, no_match)
            mapped.append(new)

        return mapped

# ======= Functions for parsing - SPECIFIC FOR FUNCTION 2 ======
'''
- These parsing functions are specifically tailored for needs of F2
- NOT to be reused anywhere else
'''


def f2_xml_data_parsing_additional_service_price_based_on_category(root: Element, expected_category: str) -> float:

    '''
    - Parsing mechanism for specific <category>
    - Based on MANDATORY elements
    - Appending values if additional service <type> is not 'None' -> the list outcome is not reflecting number of <detail> segments in the XML
    '''

    values = []
    for element in root.findall('detail'):
        category = element.find('category').text                       

        if category == expected_category:
            service = element.find("additional_service/type").text

            if service != 'None':
                service_price = element.find("additional_service/price/vat_included").text
                values.append(float(service_price))

    # Sum of the values in the list 
    # Note: '0.0' is start value for case that there is None returned like [] empty list
    values = sum(values, 0.0)

    return values


def f2_xml_data_parsing_additional_service_price(root: Element, vat_included: bool = True) -> float:

    '''
    - F2 specific XML parser
    - Based on MANDATORY element <additional_service> and MANDATORY sub-elements
    - Having controling mechanism to prevent parsing price value in case of <xs:enumeration value="None"/> in the XML
    '''

    if vat_included:
        price_path = 'price/vat_included'
    else:
        price_path = 'price/vat_excluded'


    values = []
    for element in root.findall('detail/additional_service'):
        condition_value = element.find("type").text

        if condition_value in ['ExtendedWarranty','Insurance']:
            found = element.find(price_path).text
            values.append(float(found))
        
        # Hardcoded 0.00 value. To prevent to parse price from the XML (if exists) for None service. It is a logical nonsense.
        elif condition_value == 'None':
            values.append(0.00)
        
        # XML Schema as data contract
        else:
            raise ValueError("Undefined condition in XML parser.")

    return values


# ======= DF styling ======

def adjust_df(df: pd.DataFrame, styling: bool = True) -> pd.DataFrame | Styler:

    '''
    - Unify DF column names for UI and Charts purposes
    - Optional: Formating of float/decimals
    - Principle: If column from DF present in the CONFIG, then column name and format (if requested) is changed

    - Return:
        1) DF with new column names -> pd.DataFrame
        2) DF styled with formated values -> Styler
    ''' 

    rename_columns = {}
    format_columns = {}

    for key, value in DF_CONFIG.items():
        if key in df.columns:
            new_name = value["df"]
            new_format = value.get("format")

            if new_name:
                rename_columns[key] = new_name

            if new_format:
                format_columns[new_name] = new_format       

    df_renamed = df.rename(columns=rename_columns)

    if not styling:
        return df_renamed
    
    else:
        return df_renamed.style.format(format_columns)


def display_df_exclude_hidden_columns(df_styled: Styler, config: dict, selected_key):

    columns_to_hide = {}

    for value in config.values():
        if value.get("hide", {}).get(selected_key, False):
            columns_to_hide[value["df"]] = None
        
    st.dataframe(
        df_styled,
        hide_index = True,
        column_config = columns_to_hide
        )

   
# ======= UTC time ======
def get_utc_time_custom_string() -> str:

    utc = time.gmtime()

    year = utc.tm_year
    month = utc.tm_mon
    day = utc.tm_mday
    hour = utc.tm_hour
    minute = utc.tm_min
    second = utc.tm_sec  
    weekday = utc.tm_wday

    date_custom = str("Date: %02d-%02d-%04d" % (day,month,year))
    time_custom = str("Time: %02d:%02d:%02d" % (hour,minute,second))
    day_custom = str(("Mon","Tue","Wed","Thu","Fri","Sat","Sun") [weekday])
    day_custom_2 = str("Day: "+ day_custom)
    
    return str(date_custom +" | " + day_custom_2 +" | " + time_custom + " UTC")

# ===== UI =====

def determin_validation_icon(items: list) -> str:

    icon = (
        UiConfigAndIcons.InfoText.success
        if all(items)
        else UiConfigAndIcons.InfoText.warning
    )

    return icon


def display_item_id_info_panel(data: dict):

    id_count: int = data["ids_count"]
    min_value: int = data["min"]
    max_value: int = data["max"]
    missing: list = data["missing"]["items"]
    min_max_same: bool = data["min_max"]["same"]
    is_min_1: bool = data["is_min_1"]["passed"]

    text = f"""
    Item ID **inconsistency**:
    \n- Number of items: **{id_count}**
    """

    if not is_min_1:
        append = f"""
        \n- The ID sequence does **not** start with 1 (first ID: **{min_value}**).
        """

        text = text + append


    if missing and not min_max_same:

        number = data["missing"]["count"]

        s = singular_or_plural(number)

        missing  = ", ".join(map(str,  missing))

        SPACE = "&nbsp;&nbsp;"

        append = f"""
        \n- The range between the lowest and highest IDs (**{min_value}-{max_value}**) contains **{number} missing ID{s}**{SPACE}-{SPACE}{missing}  
        """

        text = text + append

    # UI
    st.write("")
    render_info_info(text)
    st.write("")


def aggregate_value_from_df_and_apply_formatting(
        df: pd.DataFrame,
        column: str,
        operation: Literal["sum","mean"]
        ):

        '''
        - For Analytics breakdown of DF -> column sum/avg eventually other mathematical/statistical/aggregation operations
        - Applying formatting as defined in DF_CONFIG
            - If no predefined format in the DF_CONFIG -> returns the aggregation as-is

        Additional context:
            - DF_CONFIG used to keep UI consistent 
            - The same formatting as applied to UI tables/columns gets applied to these single aggregated values returned from this function
        '''


        if operation not in ["sum","mean"]:
            raise ValueError("Not existing parametr")

        math_function = {
            "sum": lambda s: s.sum(),
            "mean": lambda s: s.mean(),
        }

        value = math_function[operation](df[column])

        new_format = DF_CONFIG[column].get("format", {})

        if new_format:
            value = new_format.format(value)

        return value