import streamlit as st
import pandas as pd
import math
import time
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_success_info, render_info_info
from Subpages.Data.F2_input_data import F2_UI_CONFIG, XPATH
from Subpages.Dialog.F2_dialog import close_function_f2, display_f2_price_with_vat_toast, display_f2_payment_toast, display_f2_vat_number_toast, display_f2_warning_toast, display_f2_rating_score_zero_reviews_toast, display_f2_rating_score_bellow_one_toast, display_f2_id_toast
from Subpages.Universal.Universal_functions import display_df_index_hidden, strip_strings_in_list
from Subpages.Universal.Charts import create_pie_chart, create_bar_chart
from Subpages.Universal.Validation_XML_against_XML_Schema import validate_xml_against_xsd
from Subpages.Universal.XML_parsers import get_xml_root, xml_data_parsing_mandatory_element, xml_data_parsing_mandatory_element_conditional, xml_data_parsing_optional_element, xml_data_parsing_mandatory_attribute
from Subpages.Universal.XML_operations import xml_xsdatetime_to_python_datetime_and_string
from Subpages.Services.F2_UI_operations import initiate_session_state_f2, download_summary, display_interactive_table_and_charts
from Subpages.Expander.F2_expanders import show_expander_help, xsd_not_passed, show_expander_help_validation_process, display_rating_expander, display_item_condition_expander
from Subpages.Operational.F2_operational_functions import adjust_df, get_utc_time_custom_string, get_warning_scenario, display_warning_f2, run_sql_query_df, f2_mapping_xml_to_ui, f2_xml_data_parsing_additional_service_price, f2_xml_data_parsing_additional_service_price_based_on_category, validate_country_vat_number, validate_payment_status, validate_rating_score, display_validation_result_on_ui, input_data_validation, get_transport_company_config, validate_sum_vat_and_without_vat, validate_item_ids, display_item_id_info_panel, determin_validation_icon, validate_item_price_vat_without_vat
from Subpages.SQL.F2_SQL_queries import Sql1, Sql2,Sql3,Sql4



# ==== Session state ====
initiate_session_state_f2()

# ==== UI upload box ====

st.write("# Upload XML:")
''
''
''

upload = st.file_uploader(
    "Upload your XML file",
    type=".xml", 
    label_visibility="collapsed", accept_multiple_files=False,
    key=f"uploader_key_f2_{st.session_state.uploader_key_f2}"
    )


if upload is None:
    show_expander_help()


# ==== Main logic ====
if upload is not None:

    # st.empty used because before upload there is Help expander displayed. 
    # When upload done, st.empty() helps to clean up the UI (the expander) and replace it quickly by the spinner
    st.empty()

    with st.spinner(F2_UI_CONFIG["schema_validation"]["spinner"]):
        time.sleep(F2_UI_CONFIG["time_sleep"])

    # Validation XML against XSD
    validation_result = validate_xml_against_xsd(
        "F2",
        upload,
        "Subpages/Data/F2_XML_Schema_v4.xsd"
        )

    if validation_result == False:
        xsd_not_passed()
    

    root = get_xml_root(upload)

    #  ==== DATA PARSING FROM HEADER LEVEL XML ==== 
    data_header = {
        "customer": xml_data_parsing_mandatory_element(root,'header/customer', single_value=True).strip(),

        "invoice_number": xml_data_parsing_mandatory_element(root,'header/invoice_number', single_value=True),

        "timestamp": xml_xsdatetime_to_python_datetime_and_string(
            xml_data_parsing_mandatory_element(root,'header/timestamp', single_value=True)
        ),
        "payment_status": f2_mapping_xml_to_ui(
            xml_data_parsing_mandatory_element(root,'header/payment_status', single_value=True),
            mapping_element="payment_status"
        ),

        "to_be_paid_till": xml_data_parsing_optional_element(root,'header', 'to_be_paid_till', single_value=True),

        "currency": f2_mapping_xml_to_ui(
            xml_data_parsing_mandatory_element(root,'header/currency', single_value=True),
            mapping_element="currency"
        ),

        "vat_number": xml_data_parsing_mandatory_element(root,'header/vat_number', single_value=True),


        "total_sum": xml_data_parsing_mandatory_element(root,'header/total_price/products/vat_included', float, True),

        "total_sum_vat_excluded": xml_data_parsing_mandatory_element(root,'header/total_price/products/vat_excluded', float, True),

        "total_sum_services": xml_data_parsing_mandatory_element(root,'header/total_price/services/vat_included', float, True),

        "total_sum_services_vat_excluded": xml_data_parsing_mandatory_element(root,'header/total_price/services/vat_excluded', float, True),

        "transport_company": get_transport_company_config(
            xml_data_parsing_mandatory_element(root,'header/transport/company', single_value=True)
        ),

        "country_code": xml_data_parsing_mandatory_element(root,'header/transport/country_code', single_value=True)
    }


    data_header["country"] = f2_mapping_xml_to_ui(
        data_header["country_code"],
        mapping_element="country_code"
        )

    if data_header["to_be_paid_till"] is not None:
        data_header["to_be_paid_till"] = xml_xsdatetime_to_python_datetime_and_string(data_header["to_be_paid_till"])
    
    #  ==== DATA PARSING FROM DETAIL LEVEL XML ====   
    data_detail = {

        "list" : {
            "category": f2_mapping_xml_to_ui(
                xml_data_parsing_mandatory_element(root,'detail/category'),
                mapping_element= "category"
            ),
            "brand": strip_strings_in_list(
                xml_data_parsing_mandatory_element(root,'detail/product/brand')
            ),
            "product_name": strip_strings_in_list(
                xml_data_parsing_mandatory_element(root,'detail/product/name')
            ),

            "product_specification": xml_data_parsing_optional_element(root,'detail/product', 'specification', True, "n/a"),

            "product_price": xml_data_parsing_mandatory_element(root, XPATH["product_price"][1], float),

            "product_price_vat_excluded": xml_data_parsing_mandatory_element(root,'detail/product/price/vat_excluded', float),

            "attribute": {
                "id": xml_data_parsing_mandatory_attribute(root,'detail', 'id', int),

                "item_condition": f2_mapping_xml_to_ui(
                    xml_data_parsing_mandatory_attribute(root,'detail', 'item_condition'),
                    "item_condition"
                ),
                "rating_score": xml_data_parsing_mandatory_attribute(root,'detail/customer_review', 'score', float),

                "rating_count": xml_data_parsing_mandatory_attribute(root,'detail/customer_review', 'count', int),
            },

            # Including 'None'
            "additional_service_all": f2_mapping_xml_to_ui(
                xml_data_parsing_mandatory_element(root, 'detail/additional_service/type'),
                mapping_element="additional_service"                            
            ),

            # Price including '0.00' for None values
            "additional_service_price_including_zero": f2_xml_data_parsing_additional_service_price(root),

            # Price without VAT, including '0.00' for None values
            "additional_service_price_including_zero_vat_excluded": f2_xml_data_parsing_additional_service_price(root, False)
        },

        "sum": {     
            "additional_service_price": {
                "warranty": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'ExtendedWarranty', XPATH["additional_service_price"][2], float)
                ),

                "insurance": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'Insurance', XPATH["additional_service_price"][2], float) 
                ),
            },
            "additional_service_price_vat_excluded": {
                "warranty": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'ExtendedWarranty', XPATH["additional_service_price_vat_excluded"][2], float)
                ),

                "insurance": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'Insurance', XPATH["additional_service_price_vat_excluded"][2], float) 
                ),
            },

            # SQL 3 expander  - NOT including add.services
            "product_price_category": {
                "gaming": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','Gaming',XPATH["product_price"][2], float)
                    ),

                "mobile_phones": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','MobilePhones', XPATH["product_price"][2], float)
                    ),

                "tablets": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','Tablets', XPATH["product_price"][2], float)
                    ),    

                "pc": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','PCsAndLaptops', XPATH["product_price"][2], float)
                    ),    

                "tv": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','TV', XPATH["product_price"][2], float)
                    ),     

                "major_appliances": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','MajorAppliances', XPATH["product_price"][2], float)
                    ),   

                "households": math.fsum(
                    xml_data_parsing_mandatory_element_conditional(root,'detail','category','Households', XPATH["product_price"][2], float)
                    )
                },

            # SQL 3 expander  - INCLUDING add. services
            "additional_service_price_per_category": {
                "gaming": f2_xml_data_parsing_additional_service_price_based_on_category(root,'Gaming'),

                "mobile_phones": f2_xml_data_parsing_additional_service_price_based_on_category(root,'MobilePhones'),

                "tablets": f2_xml_data_parsing_additional_service_price_based_on_category(root,'Tablets'),

                "pc": f2_xml_data_parsing_additional_service_price_based_on_category(root,'PCsAndLaptops'),      
                
                "tv": f2_xml_data_parsing_additional_service_price_based_on_category(root,'TV'),    

                "major_appliances": f2_xml_data_parsing_additional_service_price_based_on_category(root,'MajorAppliances'),  

                "households": f2_xml_data_parsing_additional_service_price_based_on_category(root,'Households'),  
            },

            # Sum of product price having additional service
            "product_price_having": {
                "insurance": math.fsum(
                xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'Insurance', XPATH["product_price"][2], float)
                ),

                "warranty": math.fsum(
                xml_data_parsing_mandatory_element_conditional(root,'detail', XPATH["additional_service_type"][2], 'ExtendedWarranty', XPATH["product_price"][2], float)           
                )
            }
        }
    }

    data_detail["list"]["product_specification"] = strip_strings_in_list(data_detail["list"]["product_specification"])


    # ===== Split into variables or smaller objects =====

    # From header
    currency: str = data_header["currency"]

    total_sum: float = data_header["total_sum"]
    total_sum_vat_excluded: float = data_header["total_sum_vat_excluded"]

    total_sum_services: float = data_header["total_sum_services"]
    total_sum_services_vat_excluded: float = data_header["total_sum_services_vat_excluded"]

    # From detail
    sum_warranty: float = data_detail["sum"]["additional_service_price"]["warranty"]
    sum_warranty_vat_excluded: float = data_detail["sum"]["additional_service_price_vat_excluded"]["warranty"]

    sum_insurance: float = data_detail["sum"]["additional_service_price"]["insurance"]
    sum_insurance_vat_excluded: float = data_detail["sum"]["additional_service_price_vat_excluded"]["insurance"]

    sum_product_price: float = math.fsum(data_detail["list"]["product_price"])
    sum_product_price_vat_excluded: float = math.fsum(data_detail["list"]["product_price_vat_excluded"])

    number_products: int  = len(data_detail["list"]["attribute"]["id"])

    sum_product_having_insurance: float = data_detail["sum"]["product_price_having"]["insurance"]

    sum_product_having_warranty: float = data_detail["sum"]["product_price_having"]["warranty"]

    # Logical objects from detail
    category: dict = data_detail["sum"]["product_price_category"]

    category_having_services: dict = data_detail["sum"]["additional_service_price_per_category"]

    detail_list: dict = data_detail["list"]

    # Calculated variable
    to_pay: float = total_sum + total_sum_services
    to_pay_vat_excluded: float = total_sum_vat_excluded + total_sum_services_vat_excluded

    sum_services: float = sum_warranty + sum_insurance
    sum_services_vat_excluded: float = sum_warranty_vat_excluded + sum_insurance_vat_excluded


    # ===== Data preparation =====

    # Data to DFs
    # Note: *must be float due to filtring
    data_df = {
        "item_id" : detail_list["attribute"]["id"],
        "brand" : detail_list["brand"],
        "product" : detail_list["product_name"],

        **({
        "product_specification": detail_list["product_specification"]}
        if any(
            item != "n/a" for item in data_detail["list"]["product_specification"]
            )
        else {}
        ),

        "item_condition": detail_list["attribute"]["item_condition"],

        "total_price": [a + b for a, b in zip(
            detail_list["product_price"],
            detail_list["additional_service_price_including_zero"]
            )], # *float 

        "total_price_vat_excluded": [a + b for a, b in zip(
            detail_list["product_price_vat_excluded"],
            detail_list["additional_service_price_including_zero_vat_excluded"]
            )], # *float 

    
        "product_price" : detail_list["product_price"], # *float  
        "product_price_vat_excluded": detail_list["product_price_vat_excluded"],

        "category" : detail_list["category"], 

        "additional_service" : detail_list["additional_service_all"], 
        "additional_service_price" : detail_list["additional_service_price_including_zero"],  # *float  
        "additional_service_price_vat_excluded": detail_list["additional_service_price_including_zero_vat_excluded"],

        "rating_score":  detail_list["attribute"]["rating_score"],
        "rating_count":  detail_list["attribute"]["rating_count"],

        # Helper column for charts
        "brand_and_product_name": [
        f"{brand} {product}"
        for brand, product in zip(detail_list["brand"], detail_list["product_name"])
        ]
    }

    df_sql = pd.DataFrame(data_df)

    # Sorting the MASTER DataFrame once after parsing
    # All downstream queries and UI tables use consistent ordering
    # Handle XML attributes where @id is not in ascending order
    df_sql = df_sql.sort_values(by="item_id").reset_index(drop=True)


    # Creation of another DF for chart purposes
    df = adjust_df(
        df_sql.copy(),
        styling=False
    )


    # ===== Validations =====

    render_success_info("Upload complete")

    st.write("---------")
    st.write("#### Validation process")
    ''
    with st.expander("Explanation",icon=UiConfigAndIcons.Expanders.help_additional_info):
        show_expander_help_validation_process()

    ''
    st.write("1) ###### Header vs detail")

    with st.spinner(F2_UI_CONFIG["invoice_validation_header_detail"]["spinner"]):
        time.sleep(F2_UI_CONFIG["time_sleep"])

    validation_price: dict = input_data_validation(
        total_sum, 
        sum_product_price,
        currency,
        services=False,
        vat_excluded=False
    )

    validation_price_vat_excluded: dict = input_data_validation(
        total_sum_vat_excluded, 
        sum_product_price_vat_excluded,
        currency,
        services=False,
        vat_excluded=True
    )

    validation_price_services: dict = input_data_validation(
        total_sum_services, 
        sum_services,
        currency,
        services=True,
        vat_excluded=False
    )

    validation_price_services_vat_excluded: dict = input_data_validation(
        total_sum_services_vat_excluded, 
        sum_services_vat_excluded,
        currency,
        services=True,
        vat_excluded=True
    )

    pp_icon = determin_validation_icon(
        [
           validation_price["passed"], 
           validation_price_vat_excluded["passed"]
        ]
    ) 

    as_icon = determin_validation_icon(
        [
           validation_price_services["passed"], 
           validation_price_services_vat_excluded["passed"]
        ]
    ) 


    tab1, tab2 = st.tabs([
        f"{pp_icon} Product price",
        f"{as_icon} Additional services"
    ])

    with tab1:
        display_validation_result_on_ui(validation_price)
        display_validation_result_on_ui(validation_price_vat_excluded)

    with tab2:
        display_validation_result_on_ui(validation_price_services)
        display_validation_result_on_ui(validation_price_services_vat_excluded)


    scenario = get_warning_scenario(
        validation_price["passed"],
        validation_price_services["passed"])

    # to_pay
    w1_badge, w1_warning_text, w1_result = display_warning_f2(
        scenario,
        ["V2_ONLY","V1_ONLY","BOTH"],
        {
            "t1": "the **% ratio** column is impacted"
        }
        )

    # total_sum_services
    w2_badge, w2_warning_text, w2_result = display_warning_f2(
        scenario,
        ["V2_ONLY","BOTH"],
        {
            "t1": "the **% ratio** column is impacted",
            "t2": "The chart is based on incorrect data"
        }
        )

    # total_sum
    w3_badge, w3_warning_text, w3_result = display_warning_f2(
        scenario,
        ["V1_ONLY", "BOTH"],
        {
            "t1": "the **% ratio** column is impacted",
            "t2": "The chart is based on incorrect data"
        }
        )



    ''
    ''
    st.write("2) ###### Prices VAT included and VAT excluded")

    with st.spinner(F2_UI_CONFIG["invoice_validation_prices_vat"]["spinner"]):
        time.sleep(F2_UI_CONFIG["time_sleep"])

    result_validation_header_total_sum: dict = validate_sum_vat_and_without_vat(
        total_sum,
        total_sum_vat_excluded,
        "products",
        "header",
        currency
        )

    result_validation_header_total_sum_additional_services: dict = validate_sum_vat_and_without_vat(
        total_sum_services,
        total_sum_services_vat_excluded,
        "additional services",
        "header",
        currency
        )

    result_validation_detail_total_sum: dict = validate_sum_vat_and_without_vat(
        sum_product_price,
        sum_product_price_vat_excluded,
        "products",
        "detail",
        currency
        )

    result_validation_detail_total_sum_additional_services: dict = validate_sum_vat_and_without_vat(
        sum_services,
        sum_services_vat_excluded,
        "additional services",
        "detail",
        currency
        )


    pp_icon = determin_validation_icon(
        [
           result_validation_header_total_sum["passed"], 
           result_validation_detail_total_sum["passed"]
        ]
    ) 

    as_icon = determin_validation_icon(
        [
           result_validation_header_total_sum_additional_services["passed"], 
           result_validation_detail_total_sum_additional_services["passed"]
        ]
    ) 


    tab1, tab2 = st.tabs([
        f"{pp_icon} Product price",
        f"{as_icon} Additional services"
    ])

    with tab1:
        display_validation_result_on_ui(result_validation_header_total_sum)
        display_validation_result_on_ui(result_validation_detail_total_sum)

    with tab2:
        display_validation_result_on_ui(result_validation_header_total_sum_additional_services)
        display_validation_result_on_ui(result_validation_detail_total_sum_additional_services)


    ''
    ''
    st.write("3) ###### Prices VAT included and VAT excluded - detail level")

    with st.spinner(F2_UI_CONFIG["invoice_validation_prices_vat_detail"]["spinner"]):
        time.sleep(F2_UI_CONFIG["time_sleep"])

    result_validation_item_price_vat_product_price: dict = validate_item_price_vat_without_vat(
        detail_list["product_price"],
        detail_list["product_price_vat_excluded"],
        detail_list["attribute"]["id"],
        detail_list["brand"],
        detail_list["product_name"],
        "product price"
    )

    result_validation_item_price_vat_additional_service_price: dict = validate_item_price_vat_without_vat(
        detail_list["additional_service_price_including_zero"],
        detail_list["additional_service_price_including_zero_vat_excluded"],
        detail_list["attribute"]["id"],
        detail_list["brand"],
        detail_list["product_name"],
        "additional services"
    )


    pp_icon = determin_validation_icon([
        result_validation_item_price_vat_product_price["passed"]
    ]) 

    as_icon = determin_validation_icon([
        result_validation_item_price_vat_additional_service_price["passed"]
    ]) 

    tab1, tab2 = st.tabs([
        f"{pp_icon} Product price",
        f"{as_icon} Additional services"
    ])

    with tab1:
        display_validation_result_on_ui(result_validation_item_price_vat_product_price)
        if not result_validation_item_price_vat_product_price["passed"]:
            display_df_index_hidden(
                adjust_df(
                    result_validation_item_price_vat_product_price["df"],
                    styling=True
                )
            )

    with tab2:
        display_validation_result_on_ui(result_validation_item_price_vat_additional_service_price)
        if not result_validation_item_price_vat_additional_service_price["passed"]:
            display_df_index_hidden(
                adjust_df(
                    result_validation_item_price_vat_additional_service_price["df"],
                    styling=True
                )
            )



    # Additional validations
    result_validation_payment_status: dict = validate_payment_status(data_header)

    result_validation_vat_number: dict = validate_country_vat_number(data_header)

    result_validation_rating_score: dict = validate_rating_score(data_detail)

    result_validation_item_ids: dict = validate_item_ids(data_detail["list"]["attribute"]["id"])



    # ===== Data Visualization =====

    st.write("------")
    st.write("#### Data Visualization")
    
    ''
    ''
    with st.expander(f"Summary overview - Invoice - **{data_header['invoice_number']}** - {data_header['payment_status']} - {data_header['transport_company']['name']}", icon=UiConfigAndIcons.Expanders.list):

        @st.fragment
        def show_expander_invoice(w1_badge_local: str):

            '''
            - @st.fragment
                - Used to avoid rerunning the entire app when the toggle changes.

            - The function works with GLOBAL variables.
                - Main purpose: generate f-strings / display text.
                - Not the cleanest architecture, but probably the simplest way to fit
                the requirements into the Streamlit framework.

            - Troubleshooting notes:
                - Streamlit version: 1.65.0
                - w1_badge_local: str -> passed as a function parameter (LOCAL variable).

                - Reason:
                    - During fragment reruns, st.write lost the Markdown formatting
                    of the global f-string:
                    ":orange-badge[:material/warning:]"
                    - Instead of an orange badge, Streamlit displayed a plain
                    black UTF-8 symbol.

                - Fix:
                    - Pass w1_badge explicitly as a function parameter.
                    - This makes it a LOCAL variable within the fragment.
            '''


            # Toggle with small helper function
            show_vat = st.toggle("Show VAT excluded prices")

            SPACE = "&nbsp;&nbsp;&nbsp;&nbsp;"
            PRE_TEXT = f"{SPACE} VAT excluded:"

            VAT = {
                0: f"{PRE_TEXT} {to_pay_vat_excluded:,.2f} {currency}",
                1: f"{PRE_TEXT} {sum_product_price_vat_excluded:,.2f} {currency}",
                2: f"{PRE_TEXT} {sum_services_vat_excluded:,.2f} {currency}",
                3: f"{PRE_TEXT} {sum_warranty_vat_excluded:,.2f} {currency}",
                4: f"{PRE_TEXT} {sum_insurance_vat_excluded:,.2f} {currency}"
            }

            def get_vat(key):
                return VAT[key] if show_vat else ""
            # UI
            '' 
            st.write(f"**Payment:**")
            st.write(f" - State: **{data_header['payment_status']}**")

            if data_header["to_be_paid_till"] is not None:

                icon = (
                    result_validation_payment_status["badge"]
                    if result_validation_payment_status["warning_icon"]
                    else ""
                )

                st.write(f" - Payment date: **{data_header['to_be_paid_till']['date']}** till **{data_header['to_be_paid_till']['time']}** UTC{icon}")

            '' 
            st.write(f"**Sumary:**")
            st.write(f" - Invoice number: **{data_header['invoice_number']}**")
            st.write(f" - Invoice created: **{data_header['timestamp']['date']}** at **{data_header['timestamp']['time']}** UTC")
            st.write(f" - Customer: **{data_header['customer']}**")
            st.write(f" - VAT: **{data_header['vat_number']}** {result_validation_vat_number['warning']}")
            st.write(f" - Country: **{data_header['country']}** - **{data_header['country_code']}**")

            st.write(f" - Overall costs: **{to_pay:,.2f} {currency}** {w1_badge_local} {get_vat(1)}")
            st.write(f" - Number of products: **{number_products}**")
            ''
            ''
            ''
            st.write(f"**Detail:**")
            st.write(f" - Sum of products: **{sum_product_price:,.2f} {currency}** {get_vat(1)}")

            st.write(f" - Sum of additional services: **{sum_services:,.2f} {currency}** {get_vat(2)}")
            st.write(f" - Extended warranty: **{sum_warranty:,.2f} {currency}** {get_vat(3)}")
            st.write(f" - Insurance: **{sum_insurance:,.2f} {currency}** {get_vat(4)}")
            ''
            st.write(f"**Transport:**")
            st.write(f" - Company: **{data_header['transport_company']['name']}**")
            ''
            try: 
                st.image(
                    data_header['transport_company']['logo'],
                    width = (
                        data_header['transport_company']['width']
                        if data_header['transport_company']['width'] is not None
                        else "content"
                    )              
                )
            except:
                pass

        show_expander_invoice(w1_badge)


    with st.expander("SQL Queries 1 - Overview", icon=UiConfigAndIcons.Expanders.table):
        '' 
        st.write(f"- Items in **each product Category** (Total: {number_products}):")
        display_df_index_hidden(
            adjust_df(
                run_sql_query_df(
                    Sql1.sql_query_count_items_per_category,
                    df_sql
                )
            )
        )

        ''
        st.write("- Items having **additional services**:")
        display_df_index_hidden(
            adjust_df(
                run_sql_query_df(
                    Sql1.get_sql_query_count_items_where_additional_service(is_present=True),
                    df_sql
                )
            )   
        )

        ''
        st.write("- Items **without** additional service:")
        display_df_index_hidden(
            adjust_df(
                run_sql_query_df(
                    Sql1.get_sql_query_count_items_where_additional_service(is_present=False),
                    df_sql
                )
            )
        )

    with st.expander("SQL Queries 2 - Prices/Costs", icon=UiConfigAndIcons.Expanders.table):

        df_expensive_warranty = run_sql_query_df(
                Sql2.get_sql_query_boundary_item_additional_service(
                    boundary="max",
                    service="Extended warranty"
                    ),
                df_sql
                )

        df_expensive_insurance = run_sql_query_df(
                Sql2.get_sql_query_boundary_item_additional_service(
                    boundary="max",
                    service="Insurance"
                    ),
                df_sql
                )

        df_cheapest_warranty = run_sql_query_df(
                Sql2.get_sql_query_boundary_item_additional_service(
                    boundary="min",
                    service="Extended warranty"
                    ),
                df_sql
                )

        df_cheapest_insurance = run_sql_query_df(
                Sql2.get_sql_query_boundary_item_additional_service(
                    boundary="min",
                    service="Insurance"
                    ),
                df_sql
                )

        # === UI - Data visualization ====
        ''
        st.write(f"- Currency: **{currency}**")
        ''  
        st.write("- The **most expensive** item (Total price):")
        display_df_index_hidden(
            adjust_df(
            run_sql_query_df(
                Sql2.get_sql_query_boundary_item_total_price(boundary="max"),
                df_sql
                )
            )
        )


        # -------
        has_expensive_warranty = not df_expensive_warranty.empty
        has_expensive_insurance = not df_expensive_insurance.empty

        if any([
            has_expensive_warranty,
            has_expensive_insurance
            ]):

            # UI
            ''
            st.write("- The **most expensive additional service**:")
            if has_expensive_warranty:
                display_df_index_hidden(adjust_df(df_expensive_warranty))

            if has_expensive_insurance:
                display_df_index_hidden(adjust_df(df_expensive_insurance))

        # -------
        ''
        st.write("- The **cheapest** item (Total price):")
        display_df_index_hidden(
            adjust_df(
                run_sql_query_df(
                    Sql2.get_sql_query_boundary_item_total_price(boundary="min"),
                    df_sql
                    )
                )
            )


        # -------
        has_cheapest_warranty = not df_cheapest_warranty.empty
        has_cheapest_insurance = not df_cheapest_insurance.empty

        if any([
            has_cheapest_warranty,
            has_cheapest_insurance
            ]):

            # UI
            ''
            st.write("- The **cheapest additional service**:")
            if has_cheapest_warranty:
                display_df_index_hidden(adjust_df(df_cheapest_warranty))

            if has_cheapest_insurance:
                display_df_index_hidden(adjust_df(df_cheapest_insurance))


    with st.expander("SQL Queries 3 & Pie Charts - % Ratio", icon=UiConfigAndIcons.Expanders.pie_chart):

        # DF styling -> 2 decimals
        df_ratio_category = adjust_df(
            run_sql_query_df(
                Sql3.get_sql_query_ratio_sum_product_price_per_cateory(total_sum),
                df_sql
            )
        )

        df_ratio_category_with_services = adjust_df(
            run_sql_query_df(
                Sql3.get_sql_query_ratio_sum_total_price_per_category(to_pay),
                df_sql
            )
        )


        # DFs for charts
        df_ratio_category_pie = pd.DataFrame({
            "Costs": [
                category["gaming"],
                category["households"],
                category["major_appliances"],
                category["mobile_phones"],
                category["pc"],
                category["tablets"],
                category["tv"]
            ],
            "Category": [
                "Gaming",
                "Households",
                "Major Appliances",
                "Mobile phones",
                "PC",
                "Tablets",
                "TV"
            ]
        })

        df_ratio_category_with_services_pie = pd.DataFrame({
            "Costs": [
                category_having_services["gaming"],
                category_having_services["households"],
                category_having_services["major_appliances"],
                category_having_services["mobile_phones"],
                category_having_services["pc"],
                category_having_services["tablets"],
                category_having_services["tv"]
            ],
            "Category": [
                "Gaming",
                "Households",
                "Major Appliances",
                "Mobile phones",
                "PC",
                "Tablets",
                "TV"
            ]
        })

        df_ratio_services_per_category_pie = pd.DataFrame({
            "Costs": [
                category["gaming"] + category_having_services["gaming"],
                category["households"] + category_having_services["households"],
                category["major_appliances"] + category_having_services["major_appliances"],
                category["mobile_phones"] + category_having_services["mobile_phones"],
                category["pc"] + category_having_services["pc"],
                category["tablets"] + category_having_services["tablets"],
                category["tv"] + category_having_services["tv"]
            ],
            "Category": [
                "Gaming",
                "Households",
                "Major Appliances",
                "Mobile phones",
                "PC",
                "Tablets",
                "TV"
            ]
        })


        
        # ==== UI - Data visualization ====
        ''
        st.write(f"- Currency: **{currency}**")
        '' 
        st.write(f"- No. of items: **{number_products}**")

        '' 
        st.write(f"- **(1) Percentage % ratio** - **Sum product price** per **Category**. Sum: **{total_sum:,.2f} {currency}**{w3_badge}")

        # Warning logic
        if w3_result:
            if w3_warning_text:
                st.write(w3_warning_text["t1"])

        display_df_index_hidden(df_ratio_category)

        ''
        st.write(f"- **(2) Percentage % ratio** - **Total price** per **Category**. Sum: **{to_pay:,.2f} {currency}**{w1_badge}, **including** additional services **{total_sum_services:,.2f} {currency}**. {w2_badge}")

        # Warning logic
        if w1_result:
            if w1_warning_text:
                st.write(w1_warning_text["t1"])

        display_df_index_hidden(df_ratio_category_with_services)

        ''
        st.write(f"- **(3) Percentage % ratio** - **Sum additional services** per **Category**. Sum: **{total_sum_services:,.2f} {currency}**{w2_badge}")

        # Warning logic
        if w2_result:
            if w2_warning_text:
                st.write(w2_warning_text["t1"])        

        # No additional services purchased (0.00 value in <services> in header).
        # Ratio cannot be calculated due to division by zero
        if total_sum_services > 0:
            display_df_index_hidden(
                adjust_df(
                    run_sql_query_df(
                        Sql3.get_sql_query_ratio_sum_additional_services_per_category(total_sum_services),
                        df_sql
                    )
                )
            )
        else:
            render_info_info(f"Ratio is not available when the based amount is **0.00** {currency}.")     

        ''
        ''
        col1, col2 = st.columns(2, gap="medium")

        col1.plotly_chart(
            create_pie_chart(
                df_ratio_category_pie,
                "Category",
                "Costs",
                "(1) Ratio - Sum product price per Category:",
                True,
                "Costs"
                )
            )
        
        col2.plotly_chart(
            create_pie_chart(
                df_ratio_services_per_category_pie,
                "Category",
                "Costs",
                "(2) ...including add. services:",
                True,
                "Costs"
                )
            )

        # To not display empty chart
        # If no additional service purchased (DF has 0.00 in all rows)
        if (df_ratio_category_with_services_pie["Costs"] != 0).any():

            col1.plotly_chart(
                create_pie_chart(
                    df_ratio_category_with_services_pie,
                    "Category",
                    "Costs",
                    "(3) Ratio - Sum add. services per Category:",
                    True,
                    "Costs"
                    )
                )


    with st.expander("SQL Queries 4 - Average", icon=UiConfigAndIcons.Expanders.table):

        # DF styling -> 2 decimals
        df_avg_product_price = adjust_df(
            run_sql_query_df(
                Sql4.sql_query_avg_product_price_per_category,
                df_sql
                )
            )

        df_avg_product_price_including_additional_services = adjust_df(
            run_sql_query_df(
                Sql4.sql_query_avg_product_price_including_additional_services,
                df_sql
            )
        )
       
        df_avg_price_service = adjust_df(
            run_sql_query_df(
                Sql4.sql_query_avg_price_of_additional_services,
                df_sql
            )
        )

        # ===== UI =====
        ''
        st.write(f"- Currency: **{currency}**")
        '' 
        st.write("- Value visible **only** if there is more than 1 product in category (**no. of products > 1**)")
        '' 
        st.write(f"- **Average product price** per Category:")

        display_df_index_hidden(df_avg_product_price)

        ''
        st.write(f"""
        - **Average product price including additional services** per Category:
            - Δ delta = avg(Product price with add. services)  - avg(Product price)   
            - Δ delta **0.00** -> No additional service in the category  
        """)

        display_df_index_hidden(df_avg_product_price_including_additional_services)

        ''
        st.write(f"""
        - **Average price of additional services:**
        """)
        display_df_index_hidden(df_avg_price_service)
    

    with st.expander("SQL Queries 5 - Rating", icon=":material/star_half:"):
        display_rating_expander(result_validation_rating_score, df_sql)


    with st.expander("SQL Queries 6 - Item condition", icon=":material/box:"):
        display_item_condition_expander(df_sql, number_products)


    
    # ==== UI ====
    ''
    ''
    ''
    ''
    st.write("##### Interactive table and charts:")

    if not result_validation_item_ids["passed"]: 
        display_item_id_info_panel(result_validation_item_ids)

    # The full filtering logic
    display_interactive_table_and_charts(df_sql, currency)


    ''
    ''
    ''
    st.write("##### Static Charts:")

    icon_p = UiConfigAndIcons.UnifiedIcons.pie_chart
    icon_b = UiConfigAndIcons.UnifiedIcons.bar_chart

    tab1, tab2, tab3 = st.tabs([
        f"{icon_b} Cost increase additional services",
        f"{icon_p} Ratio - cost increase additional services",
        f"{icon_p} Ratio - cost increase additional services - split"
    ])

    with tab1:
        st.plotly_chart(
            create_bar_chart(
                df,
                "Brand & Product name",
                ["Product price","Additional service price"],
                )
            )

    cost_ratio_overall = pd.DataFrame({
        "Costs" : [
            total_sum,
            total_sum_services
            ],
        "Costs name" : [
            "Product price",
            "Additional services"
            ]
        })

    cost_ratio_insurance = pd.DataFrame({
        "Costs" : [
            sum_product_having_insurance,
            sum_insurance
            ],
        "Costs name" : [
            "Product price",
            "Insurance"
            ]
        })

    cost_ratio_warranty = pd.DataFrame({
        "Costs" : [
            sum_product_having_warranty,
            sum_warranty
            ],
        "Costs name" : [
            "Product price",
            "Extended warranty"
            ]
        })

    # ===== UI =====
    with tab2:

        if w2_result and w3_result:
            if w2_warning_text:
                st.write(w2_warning_text["t2"])
        else:
            if w2_result:
                if w2_warning_text:
                    st.write(w2_warning_text["t2"])

            if w3_result:
                if w3_warning_text:
                    st.write(w3_warning_text["t2"])

        st.plotly_chart(
            create_pie_chart(
                cost_ratio_overall,
                "Costs name",
                "Costs"
                )
            )

        st.write(f"- Products costs: **{total_sum:,.2f}** {currency} {w3_badge}")
        st.write(f"- Additional services costs: **{total_sum_services:,.2f}** {currency} {w2_badge}")
        st.write(f"- Sum:  **{to_pay:,.2f}** {currency} {w1_badge}")

    with tab3:

        validation_ratio_insurance = (
            (cost_ratio_insurance["Costs"] != 0).any()
        )

        validation_ratio_warranty = (
            (cost_ratio_warranty["Costs"] != 0).any()
        )

        if any([
            validation_ratio_insurance,
            validation_ratio_warranty
            ]):

            col1, col2 = st.columns(2)


            if validation_ratio_insurance:
                col1.plotly_chart(
                    create_pie_chart(
                        cost_ratio_insurance,
                        "Costs name",
                        "Costs",
                        False
                        )
                    )
                
                col1.write(f"- Products costs: **{sum_product_having_insurance:,.2f}** {currency}")
                col1.write(f"- Insurance: **{sum_insurance:,.2f}** {currency}")
                col1.write(f"- Sum:  **{(sum_product_having_insurance + sum_insurance):,.2f}** {currency}")


            if validation_ratio_warranty:
                col2.plotly_chart(
                    create_pie_chart(
                        cost_ratio_warranty,
                        "Costs name",
                        "Costs",
                        False
                        )
                    )
                
                col2.write(f"- Products costs: **{sum_product_having_warranty:,.2f}** {currency}")
                col2.write(f"- Extended warranty: **{sum_warranty:,.2f}** {currency}")
                col2.write(f"- Sum:  **{(sum_product_having_warranty + sum_warranty):,.2f}** {currency}")

        else:
            render_info_info("No chart available because no additional service purchased.")
            ''
            ''
            ''
            ''            
            ''
            ''


    st.write("------")

    
    # ===== Summary file =====

    date_string: str = get_utc_time_custom_string()

    # Specifically due to dollar sign which needed to be escaped "USD": r"\$" due to markdown language
    # This is reverting teh escaping back to visualize the sign correctly in the .txt
    # \$ -> $
    currency_unescaped = currency.replace("\\","")

    # change to UTF-8 symbol
    if w1_result:
        w1_badge = " ⚠︎"

    summary = (f"{date_string} | Validation: 1. {validation_price['outcome_text']}, 2. {validation_price_services['outcome_text']} | Receiver: {data_header['customer']} | Overall costs: {to_pay:,.2f} {currency_unescaped}{w1_badge}.")

    file_name = f"Summary-{data_header['invoice_number']}.txt"

    # Download .txt
    download_summary(
        summary,
        file_name
    )


    # ----- Notification/warning toasts ---------
    # Based on the validations 
    # At the end of the script for smooth UX feeling
    # (!) When adding new toast warning, think about logical sequence to appear on the UI

    TIME_SLEEP = 0.7

    # Validation (1)
    if not all([
        validation_price["passed"],
        validation_price_vat_excluded["passed"],
        validation_price_services["passed"],
        validation_price_services_vat_excluded["passed"],
    ]):
        display_f2_price_with_vat_toast(TIME_SLEEP)
        
    # Validation (2)
    if not result_validation_header_total_sum["passed"]:
        display_f2_warning_toast(result_validation_header_total_sum["text"], TIME_SLEEP)

    if not result_validation_header_total_sum_additional_services["passed"]:
        display_f2_warning_toast(result_validation_header_total_sum_additional_services["text"], TIME_SLEEP)

    if not result_validation_detail_total_sum["passed"]:
        display_f2_warning_toast(result_validation_detail_total_sum["text"], TIME_SLEEP)

    if not result_validation_detail_total_sum_additional_services["passed"]:
        display_f2_warning_toast(result_validation_detail_total_sum_additional_services["text"], TIME_SLEEP)

    # Validation (3)
    if not result_validation_item_price_vat_product_price["passed"]:
        display_f2_warning_toast(result_validation_item_price_vat_product_price["toast_text"], TIME_SLEEP)

    if not result_validation_item_price_vat_additional_service_price["passed"]:
        display_f2_warning_toast(result_validation_item_price_vat_additional_service_price["toast_text"], TIME_SLEEP)


    # Additional validations
    if not result_validation_item_ids["passed"]:
        display_f2_id_toast(result_validation_item_ids, TIME_SLEEP)

    display_f2_payment_toast(
        result_validation_payment_status["validation_result"],
        TIME_SLEEP
        )

    display_f2_vat_number_toast(
        result_validation_vat_number["passed"],
        data_header["country_code"],
        data_header["vat_number"],
        TIME_SLEEP
        )


    display_f2_rating_score_zero_reviews_toast(
        result_validation_rating_score["invalid"]["having_score_no_review"],
        TIME_SLEEP
        )

    display_f2_rating_score_bellow_one_toast(
        result_validation_rating_score["invalid"]["score_below_one"],
        TIME_SLEEP
        )


    # ------------------------------


    st.write("-------")
    st.button(
        "Close Function 2",
        width="stretch",
        icon=UiConfigAndIcons.Buttons.close,
        on_click = close_function_f2           
        )