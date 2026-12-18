import streamlit as st
import pandas as pd
from functools import partial
from pandas.io.formats.style import Styler
from Subpages.Data.F2_input_data import F2_SEGMENT_OPTIONS, DF_CONFIG
from Subpages.Universal.Universal_functions import get_key_based_on_value
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_warning_info
from Subpages.Dialog.APP_universal_dialog import display_download_complete_toast
from Subpages.Operational.F2_operational_functions import adjust_df, create_multiselect_options, display_df_exclude_hidden_columns, aggregate_value_from_df_and_apply_formatting
from Subpages.Universal.Charts import create_pie_chart, create_bar_chart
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

    if "key_toggle_brand_f2_interactive_table" not in st.session_state:
        st.session_state["key_toggle_brand_f2_interactive_table"] = data["brand"]["toggle_default"]

    if "key_toggle_prices_vat_excluded_f2_interactive_table" not in st.session_state:
        st.session_state["key_toggle_prices_vat_excluded_f2_interactive_table"] = data["vat_excluded"]["toggle_default"]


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
    st.session_state["key_toggle_brand_f2_interactive_table"] = data["brand"]["toggle_default"]
    st.session_state["key_toggle_prices_vat_excluded_f2_interactive_table"] = data["vat_excluded"]["toggle_default"]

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
    category_options: list = create_multiselect_options(df, "category")
    additional_services_options: list = create_multiselect_options(df, "additional_service")
    brand_options: list = create_multiselect_options(df, "brand")
    item_condition_options: list = create_multiselect_options(df, "item_condition")

    item_id_options: list = sorted(df["item_id"].tolist())

    column_additional_service_price: pd.Series = df["additional_service_price"]
    column_additional_service_price_vat_excluded: pd.Series = df["additional_service_price_vat_excluded"]

    column_product_price: pd.Series = df["product_price"]
    column_product_price_vat_excluded: pd.Series = df["product_price_vat_excluded"]
    column_total_price_vat_excluded: pd.Series = df["total_price_vat_excluded"]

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
        "brand": {
            "toggle_default": False,
            "options": brand_options,
            "selected": brand_options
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
        },       
        "item_condition": {
            "options": item_condition_options,
            "selected": item_condition_options
        },
        "vat_excluded": {

            "toggle_default": False,
            "toggle_disabled": True,

            "total_price": {
                "min": create_boundery_value_for_slider(column_total_price_vat_excluded, "min"),
                "max": create_boundery_value_for_slider(column_total_price_vat_excluded, "max"),
                "from": column_total_price_vat_excluded.min(),
                "to": column_total_price_vat_excluded.max(),               
            },
            "product_price":{
                "min": create_boundery_value_for_slider(column_product_price_vat_excluded.min(), "min"),
                "max": create_boundery_value_for_slider(column_product_price_vat_excluded.max(), "max"),
                "from": column_product_price_vat_excluded.min(),
                "to": column_product_price_vat_excluded.max()
            },
            "additional_service": {
                "min": create_boundery_value_for_slider(column_additional_service_price_vat_excluded, "min"),
                "max": create_boundery_value_for_slider(column_additional_service_price_vat_excluded, "max"),
                "from": column_additional_service_price_vat_excluded.min(),
                "to": column_additional_service_price_vat_excluded.max()
            },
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


    slider_key = "key_slider_total_price_f2_interactive_table"
    current_value = st.session_state[slider_key]


    if slider_available:
        # ---------------- Troubleshooting --------------------------------
        # Update of session state
        # Issue: 
        #   - If XML where slider is not available based on validation upper
        #   - Followed by XML where slider should be
        #   - There was an error because session state returned still [min,max] = the previous values
        #   - streamlit.errors.StreamlitValueBelowMinError: The value 11 is less than the min_value 50.

        slider_key = "key_slider_total_price_f2_interactive_table"
        current_value = st.session_state[slider_key]

        if (
            current_value[0] < min_value
            or current_value[1] > max_value
        ):
            st.session_state[slider_key] = [min_value, max_value]

        # ------------------------------------------------------------------

        # UI
        st.write("")

        from_total_price, to_total_price = st.slider(
            f"Total price ({currency})",
            min_value = min_value,
            max_value = max_value,
            step = 1,
            key="key_slider_total_price_f2_interactive_table"
        )


        data["total_price"]["from"] = from_total_price
        data["total_price"]["to"] = validate_slider_max_boundery(to_total_price, max_value)


    # Toggle - Brand
    st.write("")

    toggle_brand = st.toggle(
        "Brand",
        key="key_toggle_brand_f2_interactive_table"
        )

    if toggle_brand:
        brand = st.multiselect(
            "Brand",
            brand_options,
            default= brand_options,
            label_visibility="collapsed"
            )

        data["brand"]["selected"] = brand

        multiselect_validation(brand,"brand") 

        # UI space, if toogle on
        st.write("")
 
    # Toggle - Product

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
        "Item ID & Condition",
        key="key_toggle_item_id_f2_interactive_table"
        )

    if toggle_item_id:

        item_condition = st.multiselect(
            "Condition",
            item_condition_options,
            default = item_condition_options,
            label_visibility="collapsed"
            )

        data["item_condition"]["selected"] = item_condition

        multiselect_validation(item_condition,"condition") 

        # UI space
        st.write("")

        item_ids = st.multiselect(
            "Item ID",
            item_id_options,
            default = item_id_options,
            label_visibility="collapsed"
            )

        data["item_id"]["selected"] = item_ids

        multiselect_validation(item_ids,"ID") 

        # UI space, if toggle on
        st.write("")


    # Validations happening before toggle button 
    # If no slider to be displayed -> the toggle will not be displayed either

    # # Total price VAT excluded
    min_value_tp = data["vat_excluded"]["total_price"]["min"]
    max_value_tp = data["vat_excluded"]["total_price"]["max"]  
    slider_available_tp: bool = validate_slider_inputs(min_value_tp, max_value_tp)    

    # # Product price VAT excluded
    min_value_pp = data["vat_excluded"]["product_price"]["min"]
    max_value_pp = data["vat_excluded"]["product_price"]["max"]  
    slider_available_pp: bool = validate_slider_inputs(min_value_pp, max_value_pp)   

    # # Additional services VAT excluded
    min_value_as = data["vat_excluded"]["additional_service"]["min"]
    max_value_as = data["vat_excluded"]["additional_service"]["max"]  
    slider_available_as: bool = validate_slider_inputs(min_value_as, max_value_as)        

    if any([
        slider_available_tp, 
        slider_available_pp, 
        slider_available_as
    ]):
        data["vat_excluded"]["toggle_disabled"] = False


    # Toggle - Prices VAT excluded
    toggle_prices_vat_excluded = st.toggle(
        "Prices VAT excluded",
        key="key_toggle_prices_vat_excluded_f2_interactive_table",
        disabled = data["vat_excluded"]["toggle_disabled"]
        )

    if toggle_prices_vat_excluded:
        # UI 
        st.write("")

        # Slider - Total price VAT excluded                                 
        if slider_available:
            from_total_price_wv, to_total_price_wv = st.slider(
                f"Total price ({currency})",
                min_value = min_value_tp,
                max_value = max_value_tp,
                value = [
                    min_value_tp,
                    max_value_tp
                ],
                step = 1,

                # Key not in session state
                # Just to distinguish it due to same widget name 
                key = "key_slider_total_price_vat_excluded_f2_interactive_table"
            ) 
        
            # UI space, if slider on
            st.write("")

            data["vat_excluded"]["total_price"]["from"] = from_total_price_wv
            data["vat_excluded"]["total_price"]["to"] = validate_slider_max_boundery(to_total_price_wv, max_value_tp)               


        # Slider - Product price VAT excluded                             
        if slider_available:
            from_product_price_wv, to_product_price_wv = st.slider(
                f"Product price ({currency})",
                min_value = min_value_pp,
                max_value = max_value_pp,
                value = [
                    min_value_pp,
                    max_value_pp
                ],
                step = 1,

                # Key not in session state
                # Just to distinguish it due to same widget name 
                key = "key_slider_product_price_vat_excluded_f2_interactive_table"
            ) 
        
            # UI space, if slider on
            st.write("")

            data["vat_excluded"]["product_price"]["from"] = from_product_price_wv
            data["vat_excluded"]["product_price"]["to"] = validate_slider_max_boundery(to_product_price_wv, max_value_pp)    


        # Slider - Additional service price VAT excluded  
        if slider_available:
            from_additional_service_price_wv, to_additional_service_price_wv = st.slider(
                f"Additional service price ({currency})",
                min_value = min_value_as,
                max_value = max_value_as,
                value = [
                    min_value_as,
                    max_value_as
                ],
                step = 1,

                # Key not in session state
                # Just to distinguish it due to same widget name 
                key = "key_slider_additional_service_vat_excluded_f2_interactive_table"
            ) 
        
            # UI space, if slider on
            st.write("")

            data["vat_excluded"]["additional_service"]["from"] = from_additional_service_price_wv
            data["vat_excluded"]["additional_service"]["to"] = validate_slider_max_boundery(to_additional_service_price_wv, max_value_as)    

    # ===== Final filtering in the original DF =====
    df_filtered = df[
            df["category"].isin(data["category"]["selected"])
            & df["total_price"].between(
                data["total_price"]["from"],
                data["total_price"]["to"]
            )
            & df["product_price"].between(
                data["product_price"]["from"],
                data["product_price"]["to"]
            )
            & df["additional_service"].isin(data["additional_service"]["selected"])
            & df["additional_service_price"].between(
                data["additional_service"]["from"],
                data["additional_service"]["to"]
            )
        ]

    if toggle_brand:
        df_filtered = df_filtered[
            df_filtered["brand"].isin(data["brand"]["selected"])
        ]

    if toggle_product and search_text:
        df_filtered = df_filtered[
            df_filtered["product"].str.contains(
                search_text,
                case=False,
                na=False,
                regex=False
            )
        ]

    if toggle_item_id:
        df_filtered = df_filtered[
            df_filtered["item_id"].isin(data["item_id"]["selected"])
        ]

        df_filtered = df_filtered[
            df_filtered["item_condition"].isin(data["item_condition"]["selected"])
        ]

    if toggle_prices_vat_excluded:
        df_filtered = df_filtered[
            df_filtered["total_price_vat_excluded"].between(
                data["vat_excluded"]["total_price"]["from"],
                data["vat_excluded"]["total_price"]["to"]
            )
            & df_filtered["product_price_vat_excluded"].between(
                data["vat_excluded"]["product_price"]["from"],
                data["vat_excluded"]["product_price"]["to"]
            )
            & df_filtered["additional_service_price_vat_excluded"].between(
                data["vat_excluded"]["additional_service"]["from"],
                data["vat_excluded"]["additional_service"]["to"]
            )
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
        segment_table: str = st.segmented_control(
        "Type of table",
        label_visibility="collapsed",
        options = F2_SEGMENT_OPTIONS.values(),
        default = F2_SEGMENT_OPTIONS["s1"]
        )

        display_df_exclude_hidden_columns(
            df_filtered_styled,
            DF_CONFIG,
            get_key_based_on_value(F2_SEGMENT_OPTIONS, segment_table)
        )


        if not df_filtered.empty:
            # Partial application of the function 
            extract = partial(
                aggregate_value_from_df_and_apply_formatting,
                df_filtered
            )

            with st.expander("Actual Column Statistics - Breakdown", icon=UiConfigAndIcons.Expanders.list):

                st.write(f"- No. of items: **{df_filtered['item_id'].count()}**")

                SPACE = "&nbsp;&nbsp;&nbsp;&nbsp;"

                st.write(f"""
                - Total price:
                    - VAT included{SPACE}-{SPACE}Sum:{SPACE}**{extract("total_price", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("total_price", "mean")}** {currency}
                    - VAT excluded:{SPACE}-{SPACE}Sum:{SPACE}**{extract("total_price_vat_excluded", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("total_price_vat_excluded", "mean")}** {currency}
                """)

                st.write(f"""
                - Product price:
                    - VAT included:{SPACE}-{SPACE}Sum:{SPACE}**{extract("product_price", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("product_price", "mean")}** {currency}
                    - VAT excluded:{SPACE}-{SPACE}Sum:{SPACE}**{extract("product_price_vat_excluded", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("product_price_vat_excluded", "mean")}** {currency}
                """)

                st.write(f"""
                - Additional service price:
                    - VAT included:{SPACE}-{SPACE}Sum:{SPACE}**{extract("additional_service_price", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("additional_service_price", "sum")}** {currency}
                    - VAT excluded:{SPACE}-{SPACE}Sum:{SPACE}**{extract("additional_service_price_vat_excluded", "sum")}** {currency}{SPACE}{SPACE}Avg:{SPACE}**{extract("additional_service_price_vat_excluded", "sum")}** {currency}
                """)

                st.write(f"""
                - Rating:
                    - Stars ★{SPACE}-{SPACE}Sum:{SPACE}**{extract("rating_score", "sum")}**{SPACE}{SPACE}Avg:{SPACE}**{extract("rating_score", "mean")}**
                    - Reviews{SPACE}-{SPACE}Sum:{SPACE}**{extract("rating_count", "sum")}**{SPACE}{SPACE}Avg:{SPACE}**{extract("rating_count", "mean"):.1f}**
                """)


    if not df_filtered_ui_names.empty:    
        with tab2:
            st.plotly_chart(
                create_pie_chart(
                    df_filtered_ui_names,
                    "Brand & Product name",
                    "Product price",
                    False
                    )
                )
    
        with tab3:
            st.plotly_chart(
                create_bar_chart(
                    df_filtered_ui_names,
                    "Brand & Product name",
                    "Product price",
                    )
                )


@st.fragment
def download_summary(data: str, file_name: str):
    st.write("#### Summary")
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