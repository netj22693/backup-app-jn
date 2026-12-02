import streamlit as st
import pandas as pd
from pandas.io.formats.style import Styler
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_warning_info
from Subpages.Dialog.APP_universal_dialog import display_download_complete_toast
from Subpages.Operational.F2_operational_functions import adjust_df
from Subpages.Universal.Charts import create_pie_chart, create_bar_chart
from Subpages.Universal.Universal_functions import display_df_index_hidden
from Subpages.Universal.UI_related_functions import validate_slider_max_boundery, create_boundery_value_for_slider, validate_slider_inputs

def initiate_session_state_f2_interactive_table(data: dict[list | bool | float]):

    '''
    - Initiating session states for purpose/possibility of reseting filters
    '''

    # Toogles
    if "key_toggle_additional_service_f2_interactive_table" not in st.session_state:
        st.session_state["key_toggle_additional_service_f2_interactive_table"] = data["additional_service"]["toggle_default"]

    if "key_toggle_product_f2_interactive_table" not in st.session_state:
        st.session_state["key_toggle_product_f2_interactive_table"] = data["product_price"]["toggle_default"]

    if "key_toggle_item_id_f2_interactive_table" not in st.session_state:
        st.session_state["key_toggle_item_id_f2_interactive_table"] = data["item_id"]["toggle_default"]


    # Multiselect
    if "key_multiselect_category_f2_interactive_table" not in st.session_state:
        st.session_state["key_multiselect_category_f2_interactive_table"] = data["category"]["options"]


    # Sliders
    if "key_slider_total_price_f2_interactive_table" not in st.session_state:
        st.session_state["key_slider_total_price_f2_interactive_table"] = [
            data["total_price"]["min"],
            data["total_price"]["max"]
        ]

def reset_filters_f2_interactive_table(data: dict[list | bool | float]):

    '''
    Reset button to clear all applied filters
    '''

    # Toogles
    st.session_state["key_toggle_additional_service_f2_interactive_table"] = data["additional_service"]["toggle_default"]
    st.session_state["key_toggle_product_f2_interactive_table"] = data["product_price"]["toggle_default"]
    st.session_state["key_toggle_item_id_f2_interactive_table"] = data["item_id"]["toggle_default"]

    # Multiselects
    st.session_state["key_multiselect_category_f2_interactive_table"] = data["category"]["options"]

    # Sliders
    st.session_state["key_slider_total_price_f2_interactive_table"] = [
            data["total_price"]["min"],
            data["total_price"]["max"]
        ]


def initiate_session_state_f2():

    '''
    - The session state is used for having possibility to completelly clear the F2 when Close X button used
    - The session is reset by += 1 in the close_function_f2() triggered as on_click parameter in the close button
    '''

    if "uploader_key_f2" not in st.session_state:
        st.session_state.uploader_key_f2 = 0


def multiselect_validation(values: list, text: str):
        if len(values) == 0:
            render_warning_info(f"At least 1 {text} needs to be selected.")


# ====== Main filtering logic Multiselects, Sliders, dynamic DF =======

@st.fragment()
def display_interactive_table_and_charts(df:pd.DataFrame, currency: str) -> pd.DataFrame:

    '''
    - Uses @st.fragment
    - UI Function with widgets (2 multiselect + 2 sliders)
    - Dynamic DF based on the filtering
    - Dysplaing charts
    '''

    # Creation of option lists
    category_options: list = sorted(df["category"].dropna().unique().tolist())
    additional_services_options: list = sorted(df['additional_service'].dropna().unique().tolist())

    item_id_options: list = sorted(df["item_id"].tolist())

    column_additional_service_price: pd.Series = df["additional_service_price"]
    column_product_price: pd.Series = df["product_price"]
    column_total_price: pd.Series = df["total_price"]


    # UI data contract
    data = {
        "category": {
            "options": category_options,
            "selected": category_options
        },
        "additional_service": {
            "toggle_default": False,
            "options": additional_services_options,
            "selected": additional_services_options,
            "min": create_boundery_value_for_slider(column_additional_service_price, "min"),
            "max": create_boundery_value_for_slider(column_additional_service_price, "max"),
            "from": column_additional_service_price.min(),
            "to": column_additional_service_price.max()
        },
        "product_price":{
            "toggle_default": False,
            "min": create_boundery_value_for_slider(column_product_price.min(), "min"),
            "max": create_boundery_value_for_slider(column_product_price.max(), "max"),
            "from": column_product_price.min(),
            "to": column_product_price.max()
        },
        "total_price":{
            "min": create_boundery_value_for_slider(column_total_price, "min"),
            "max": create_boundery_value_for_slider(column_total_price, "max"),
            "from": column_total_price.min(),
            "to": column_total_price.max(),
        },
        "item_id": {
            "toggle_default": False,
            "options": item_id_options,
            "selected": item_id_options
        }
    }

    # Session state  initiation
    initiate_session_state_f2_interactive_table(data)


    # Multiselect - Category
    st.write("")
    category = st.multiselect(
        "Category",
        category_options,
        key = "key_multiselect_category_f2_interactive_table"
    )  

    data["category"]["selected"] = category

    multiselect_validation(category, "category")


    # Slider - Total price 
    min_value = data["total_price"]["min"]
    max_value = data["total_price"]["max"]
    slider_available: bool = validate_slider_inputs(min_value, max_value)

    if slider_available:
        # UI
        st.write("")

        from_total_price, to_total_price = st.slider(
            f"Total price ({currency})",
            min_value = min_value,
            max_value = max_value,
            value = [
                min_value,
                max_value
            ],
            step = 1,
            key="key_slider_total_price_f2_interactive_table"
        )


        data["total_price"]["from"] = from_total_price
        data["total_price"]["to"] = validate_slider_max_boundery(to_total_price, max_value)

 
    # Toggle - Product
    st.write("")

    toggle_product = st.toggle(
        "Product",
        key="key_toggle_product_f2_interactive_table"
        )

    if toggle_product:

        # max_chars set based on XML Schema limit for the <product_name> element
        search_text = st.text_input(
            "Product",
            label_visibility="collapsed",
            placeholder="Type product name...",
            max_chars=50,
            live=True
            ).strip()

        # UI space, if toogle on
        st.write("")

        # Slider - Product price
        min_value = data["product_price"]["min"]
        max_value = data["product_price"]["max"]
        slider_available: bool = validate_slider_inputs(min_value, max_value)

        if slider_available:
            from_product_price, to_product_price = st.slider(
                f"Product price ({currency})",
                min_value = min_value,
                max_value = max_value,
                value = [
                    min_value,
                    max_value
                ],
                step = 1,
            )

            # UI space, if slider on
            st.write("")

            data["product_price"]["from"] = from_product_price
            data["product_price"]["to"] = validate_slider_max_boundery(to_product_price, max_value)



    # Multiselect - Additional service
    toggle_additional_service = st.toggle(
        "Additional service",
        key="key_toggle_additional_service_f2_interactive_table"
        )

    if toggle_additional_service:

        additional_services = st.multiselect(
            "Service",
            additional_services_options,
            default = additional_services_options,
            label_visibility="collapsed"
            )

        data["additional_service"]["selected"] = additional_services

        multiselect_validation(additional_services,"service") 
 
        
        # UI 
        st.write("")

        # Slider - price additional services  
        min_value = data["additional_service"]["min"]
        max_value = data["additional_service"]["max"]  
        slider_available: bool = validate_slider_inputs(min_value, max_value)

        if slider_available:
            from_price_ads, to_price_ads = st.slider(
                f"Service price ({currency})",
                min_value = min_value,
                max_value = max_value,
                value = [
                    min_value,
                    max_value
                ],
                step = 1
            ) 
        
            # UI space, if slider on
            st.write("")

            data["additional_service"]["from"] = from_price_ads
            data["additional_service"]["to"] = validate_slider_max_boundery(to_price_ads, max_value)       


    # Toggle - Item ID
    toggle_item_id = st.toggle(
        "Item ID",
        key="key_toggle_item_id_f2_interactive_table"
        )

    if toggle_item_id:

        item_ids = st.multiselect(
            "Item ID",
            item_id_options,
            default = item_id_options,
            label_visibility="collapsed"
            )

        data["item_id"]["selected"] = item_ids

        multiselect_validation(item_ids,"ID") 


    # ===== Final filtering in the original DF =====
    df_filtered = df[
        (
            df["category"].isin(data["category"]["selected"])
        )
        & (
            (df["total_price"] <= data["total_price"]["to"])
            & (df["total_price"] >= data["total_price"]["from"])
        )
        & (
            (df["product_price"] <= data["product_price"]["to"]) 
            & (df["product_price"] >= data["product_price"]["from"])
        )
        & (
            df["additional_service"].isin(data["additional_service"]["selected"])
        )
        & (
            (df["additional_service_price"] <= data["additional_service"]["to"])
            & (df["additional_service_price"] >= data["additional_service"]["from"])
        )
    ]

    if toggle_product and search_text:
        df_filtered = df_filtered[
            df_filtered["product"].str.contains(search_text, case=False)
        ]

    if toggle_item_id:
        df_filtered = df_filtered[
            df_filtered["item_id"].isin(data["item_id"]["selected"])
        ]



    # DF adjustment prior data visualization
    df_filtered_styled: Styler = adjust_df(df_filtered)
    df_filtered_ui_names: pd.DataFrame = adjust_df(df_filtered, styling=False)

    # Reset button
    st.write("")
    st.write("")

    # Reset button 
    st.button(
        "Reset filters",
        on_click = reset_filters_f2_interactive_table,
        args=(data,),
        width="stretch",
        icon=UiConfigAndIcons.Buttons.reset,
        key="key_reset_button_f2_interactive_table"
        )

    # ===== UI =====
    st.write("")
    st.write("")

    icon_t = UiConfigAndIcons.UnifiedIcons.table
    icon_p = UiConfigAndIcons.UnifiedIcons.pie_chart
    icon_b = UiConfigAndIcons.UnifiedIcons.bar_chart

    tab1, tab2, tab3 = st.tabs([
        f"{icon_t} Overview ({currency})",
        f"{icon_p} Ratio - Product price",
        f"{icon_b} Product price"
    ])

    with tab1:
        display_df_index_hidden(df_filtered_styled)

    if not df_filtered_ui_names.empty:    
        with tab2:
            st.plotly_chart(
                create_pie_chart(
                    df_filtered_ui_names,
                    "Product",
                    "Product price",
                    False
                    )
                )
    
        with tab3:
            st.plotly_chart(
                create_bar_chart(
                    df_filtered_ui_names,
                    "Product",
                    "Product price",
                    )
                )


@st.fragment
def download_summary(data: str, file_name: str):
    st.write("#### Summary:")
    st.write("Short summary of the XML invoice, including result of the validation.")

    st.image("Pictures/Function_2/F2_txt_oveview_v2.svg")

    st.write("")
    st.write("")
    st.write("")

    if st.download_button(
        "Download",
        data=data,
        file_name= file_name,
        icon= UiConfigAndIcons.Buttons.download,
        width="stretch"
        ):
            
        display_download_complete_toast()