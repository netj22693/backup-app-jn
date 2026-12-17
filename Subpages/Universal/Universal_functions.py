import pandas as pd
import logging
import streamlit as st
from typing import Literal
from app_logging import inicialization_logging


'''
Purpose of this .py file
- Simple generic functions which can be reused across Functions FX
- No specific Function/Business domain logic
'''

# ===== Inicialization for logging ===== 
inicialization_logging()



def singular_or_plural(input_value: int | float) -> str:
    """
    Used for determining if day/days, hour/hours, route/routes, etc.
    """
    if input_value == 1:
        return ""
    else:
        return "s"

# ===== DF operations =====
def adjust_index_in_df(df: pd.DataFrame, operation: str = "PLUS", num: int = 1) -> pd.DataFrame:
    '''
    Moves DF indexes up/down based on parameters 'operation' and 'number'
    - PLUS +
    - MINUS - 

    E.g.: Index +1: 0, 1, 2 -> 1, 2, 3

    (!) Must be used befor df.styling
    '''

    if operation == "PLUS":
        df.index = df.index + num

    elif operation == "MINUS":
        df.index = df.index - num
    else:
        logging.warning("Universal function - adjust_index_in_df() - FAIL - Incorrect operation")

    return df


def display_df_index_hidden(df: pd.DataFrame, column = None):

    '''
    - Simple wrapper to display DF
    '''

    prefix = (
        column
        if column is not None
        else st
    )


    prefix.dataframe(
        df,
        hide_index=True,
        width="stretch"
        )


# ===== Dictionary operations =====
def get_key_based_on_value(data: dict, searched_value: str) -> str:

    for key, value in data.items():
        if value == searched_value:
            return key

        
def extract_keys_from_dict_and_adjust(
        data: dict,
        operation: Literal["capitalize", "upper"] | None = None,
        sorting: bool = False
        ) -> list:  

    data_list = list(data.keys())
    
    if operation == "capitalize":
        data_list = [x.capitalize() for x in data_list]

    if operation == "upper":
        data_list = [x.upper() for x in data_list]

    if sorting:
        data_list.sort()

    return data_list


def format_integer_number(value: int | float) -> str:
    return f"{value:,.0f}".replace(",", " ")


def extract_keys_map_them_to_list(data: dict):
    return list(map(str, data.keys()))

# ===== STR list =====
def strip_strings_in_list(data: list[str]) -> list[str]:
    return [item.strip() for item in data]