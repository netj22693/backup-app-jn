import streamlit as st
import time
from Subpages.Data.F2_input_data import PAYMENT_VALIDATION_CONFIG
from Subpages.Universal.Universal_functions import singular_or_plural
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources import Assets
from Subpages.Resources_ui_objects import render_function_page, render_description_page, render_specific_page

# ==== Toasts ====
def display_f2_price_with_vat_toast(time_sleep: float | int):

    '''
    - Related to F2 XML data validations
    '''

    time.sleep(time_sleep)

    st.toast(
        f"Validation (1) **not** passed. Data inconsistency. Affected visualizations **are marked**.",
        duration= UiConfigAndIcons.Toasts.duration["read_and_find"],
        icon= UiConfigAndIcons.Toasts.warning
    )


def display_f2_rating_score_zero_reviews_toast(result_validation: dict, time_sleep: float | int):

    if not result_validation["passed"]:

        time.sleep(time_sleep)

        number = result_validation["count_items"]
        s = singular_or_plural(number)

        st.toast(
            f"There is **{number}** item{s} having rating score ★ but **0 reviews**. Data **inconsistency**.",
            duration = UiConfigAndIcons.Toasts.duration["important_notification"],
            icon = UiConfigAndIcons.Toasts.info
        )

def display_f2_rating_score_bellow_one_toast(result_validation: dict, time_sleep: float | int):

    if not result_validation["passed"]:

        time.sleep(time_sleep)

        number = result_validation["count_items"]
        s = singular_or_plural(number)

        st.toast(
            f"There is **{number}** item{s} having rating score ★ **lower than 1**. Data **inconsistency**.",
            duration = UiConfigAndIcons.Toasts.duration["important_notification"],
            icon = UiConfigAndIcons.Toasts.info
        )


def display_f2_vat_number_toast(
        result: bool,
        country_code: str,
        vat_number: str,
        time_sleep: float | int
        ):

    if not result:

        time.sleep(time_sleep)

        st.toast(
            f"Country code **{country_code}** does not correspond to VAT number prefix **{vat_number}**.",
            duration = UiConfigAndIcons.Toasts.duration["read_and_find"],
            icon = UiConfigAndIcons.Toasts.warning
        )


def display_f2_payment_toast(state: str, time_sleep: float | int):

    config = PAYMENT_VALIDATION_CONFIG.get(state)

    if config["toast"]:

        time.sleep(time_sleep)

        if config["type"] == "warning":
            duration = UiConfigAndIcons.Toasts.duration["read_and_find"]
        else:
            duration = UiConfigAndIcons.Toasts.duration["important_notification"]
        
        st.toast(
            config["text"],
            duration = duration,
            icon= config["icon"]
        )

def display_f2_warning_toast(text: str, time_sleep: float | int):

    '''
    - Generic toast where text comes built already from validation function
    '''

    time.sleep(time_sleep)

    st.toast(
        text,
        duration = UiConfigAndIcons.Toasts.duration["read_and_find"],
        icon = UiConfigAndIcons.Toasts.warning
    )

def display_f2_id_toast(data: dict, time_sleep: int | float):

    time.sleep(time_sleep)

    missing: list = data["missing"]["items"]
    min_max_same: bool = data["min_max"]["same"]

    append = ""

    if missing and not min_max_same:

        number = data["missing"]["count"]

        s = singular_or_plural(number)

        append = f" There is **{number}** missing ID{s} within provided min-max range."

    st.toast(
        f"Item ID **inconsistency**.{append} More details below.",
        duration = UiConfigAndIcons.Toasts.duration["important_notification"],
        icon = UiConfigAndIcons.Toasts.info
    )
    
# ==== Final close dialog ====
@st.dialog("Go to:")
def close_function_f2():

    st.session_state.uploader_key_f2 += 1

    render_description_page(
        label = "Function 3 & 4 - Description",
        page= Assets.Paths.Description.f3_f4       
    )

    render_function_page(
        label = "Function 3",
        page= Assets.Paths.Function.f3        
    )

    render_specific_page("home_page")