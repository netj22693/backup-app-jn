import streamlit as st
import pandas as pd
from functools import partial
from Subpages.Resources import Assets
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_error_info, render_link_button, render_info_info
from Subpages.Universal.Charts import create_bar_chart, create_pie_chart
from Subpages.Universal.Universal_functions import singular_or_plural, display_df_index_hidden
from Subpages.Data.F2_input_data import DF_CONFIG
from Subpages.SQL.F2_SQL_queries import Sql5, Sql6
from Subpages.Operational.F2_operational_functions import display_df_exclude_hidden_columns, adjust_df, run_sql_query_df, create_multiselect_options, aggregate_value_from_df_and_apply_formatting

def show_expander_help():

    with st.expander(
        "Help",
        icon= UiConfigAndIcons.Expanders.help_additional_info
        ):

        st.write("**What file?**")
        st.write("- Only **XML** is allowed to be uploaded")
        st.write("- You can use any of the **predefined files**")

        render_link_button(
            label= "Function 1",
            url= Assets.Links.App.f1_function            
        )

        st.write("-------")
        st.write("**Advanced approach:**")
        st.write("- If you know XML and XSD principles, you can try this")
        st.write("- The XML files can be **customized** or you can create **your own** following a template/structure")

        st.write("")
        st.write("")
        st.write("Steps:")
        st.write("""
            1) Go to Function 1
                - **Either** you can **customize** the predefines files 1), 2), 3)
                - **Or** you can **create your own** from scratch. You can use template 4) for the beginning
                                
            """)
        
        render_link_button(
            label = "Function 1",
            url= Assets.Links.App.f1_function           
        )

        st.write("2) Download a XML file")
        st.write("3) Do/change/customize it how you like but **follow rules of XML Schema**")

        render_link_button(
            label = "XML Schema",
            url= Assets.Links.App.f2_xml_xsd          
        )



def show_expander_help_validation_process():
    
    st.write("""
    **Some** calculations & analytics dashboards are **based on header** values and **some on detai**l values. If not in sync **warnings are displayed**.
    """)

    st.write("")
    st.write("""
    1) Header vs detail
        - Validation if **header** value **equal to sum of detail** lines
        - Both VAT included and VAT excluded 
    """)

    st.write("""
    2) Prices VAT included and VAT excluded
        - Validation if **header** value **VAT included is higher than VAT excluded**
        - Validation if **sum of detail** values **VAT included is higher than VAT excluded**
    """)

    st.write("""
    3) Prices VAT included and VAT excluded - detail
        - Validation if **detail line** value **VAT included is higher than VAT excluded**
    """)

    st.write("")
    st.image("Pictures/Function_2/F2_validation_help_v2.svg")

    st.write("")
    st.write("""
    - More info about the XML design and principle:
    """)


    render_link_button(
        label = "XML Schema description",
        url= Assets.Links.App.f2_xml_xsd          
    )



# ==== XSD not passed ====
def xsd_not_passed():

    render_error_info("XML is not valid")

    with st.expander(
        "Help - XML is not valid",
        icon=UiConfigAndIcons.Expanders.help_additional_info
        ):


        st.write("- Please check the uploaded file")

        st.write("- Data  or structure is not line with XML Schema")

        st.write("")
        st.write("**How to fix this?**")
        st.write("- **Either** you can use any of the **predefined files**:")

        render_link_button(
            label="Function 1",
            url= Assets.Links.App.f1_function
        )

        st.write("")
        st.write("- **Or** you can see more about the XSD/XML definition for this Function 2 -> which should help to fix. **XSD** is at the bottom of the page")

        render_link_button(
            label = "XML Schema description",
            url= Assets.Links.App.f2_xml_xsd          
        )

    st.stop()


# ===== SQL 5 - Expander rating =====

@st.fragment()
def display_rating_expander(data: dict, df_sql: pd.DataFrame):

    issue_item: dict = data["invalid"]["having_score_no_review"]["items"]
    issue_item_score: dict = data["invalid"]["score_below_one"]["items"]


    # Supplementary tables
    if issue_item:

        number = data["invalid"]["having_score_no_review"]["count_items"]
        s = singular_or_plural(number)

        render_info_info(f"Item{s} ({number}) recognized as having rating ★  but **0 review count** -> **data inconsistency**.")

        display_df_exclude_hidden_columns(
            adjust_df(
                run_sql_query_df(
                    Sql5.get_sql_query_specific_items(
                        data["invalid"]["having_score_no_review"]["sql_string"]
                        ),
                    df_sql
                    )
                ),
            DF_CONFIG,
            "r1"
        )

        # UI
        st.write("")


    if issue_item_score:

        number = data["invalid"]["score_below_one"]["count_items"]
        s = singular_or_plural(number)


        render_info_info(f"Item{s} ({number}) recognized as having rating ★  **lower than 1** -> **data inconsistency**. One ★ is minimum.")

        display_df_exclude_hidden_columns(
            adjust_df(
                run_sql_query_df(
                    Sql5.get_sql_query_specific_items(
                        data["invalid"]["score_below_one"]["sql_string"]
                        ),
                    df_sql
                    )
                ),
            DF_CONFIG,
            "r1"
        )

        # UI
        st.write("")

    # Main table
    include_items_score_below_one = False
    exclude_items_having_score_no_review = False

    if issue_item_score:
        include_items_score_below_one = st.toggle(
            "Include items having score below 1 ★"
        )

    include_without_reviews = st.toggle(
        "Include items having 0 reviews",
        disabled=data["ui"]["toggle"]["include_items_having_zero_review_disabled"]
        )

    if include_without_reviews:
        if issue_item:

            col1, col2 = st.columns([0.01, 0.99])
            exclude_items_having_score_no_review = col2.toggle("Exclude items having ★ rating but 0 review count")


    df_rating: pd.DataFrame = run_sql_query_df(
        Sql5.get_sql_query_avg_rating(
            data,
            include_items_score_below_one,
            include_without_reviews,
            exclude_items_having_score_no_review
            ),
        df_sql
        )

    
    # UI
    st.write("")
    display_df_index_hidden(
        adjust_df(df_rating)
        )
    
    st.caption("Products can be rated from 1 to 5 ★.")


    if not df_rating.empty:
        # Partial application of the function 
        extract = partial(
            aggregate_value_from_df_and_apply_formatting,
            df_rating
        )


        SPACE = "&nbsp;&nbsp;&nbsp;&nbsp;"

        with st.container(border=True):
            st.write(f"- Number of items: **{df_rating['count_items'].sum()}**")

            st.write(f"""
            - Avg rating ★{SPACE}-{SPACE}Sum:{SPACE}**{extract("average_rating", "sum")}**{SPACE}{SPACE}Avg:{SPACE}**{extract("average_rating", "mean")}**
            - Reviews{SPACE}-{SPACE}Sum:{SPACE}**{extract("rating_count", "sum")}**{SPACE}{SPACE}Avg:{SPACE}**{extract("rating_count", "mean"):.1f}**
            - Avg number of reviews{SPACE}-{SPACE}Sum:{SPACE}**{extract("average_rating_count", "sum")}**{SPACE}{SPACE}Avg:{SPACE}**{extract("average_rating_count", "mean")}**
            """)


        df_rating_ui_names: pd.DataFrame = adjust_df(df_rating, styling=False)

        st.plotly_chart(
            create_bar_chart(
                df_rating_ui_names,
                "Category",
                "Avg rating ★"
            )
        )


# ===== SQL 6 - Expander item condition =====

def display_item_condition_expander(df_sql: pd.DataFrame, number_products: int):

    category_options: list = create_multiselect_options(df_sql, "category")

    df_overall: pd.DataFrame = run_sql_query_df(
            Sql6.get_sql_query_item_condition_by_category(),
            df_sql
        )


    # UI
    st.write(f"- No. of items: **{number_products}**")

    col1, col2 = st.columns(2)

    display_df_index_hidden(
        adjust_df(df_overall),
        col1
    )

    col2.plotly_chart(
        create_pie_chart(
            df_overall,
            "item_condition",
            "count"
        ),
        width = 280,
        height = 280
    )

    # ===== Split based on categories =====
    tabs = st.tabs(category_options)

    for tab, item in zip(tabs, category_options):
        with tab:

            df: pd.DataFrame = run_sql_query_df(
                    Sql6.get_sql_query_item_condition_by_category(item),
                    df_sql
                )

            # UI
            st.write(f"- No. of items: **{df['count'].sum()}**")
            
            col1, col2 = st.columns(2)

            display_df_index_hidden(
                adjust_df(df),
                col1
            )

            col2.plotly_chart(
                create_pie_chart(
                    df,
                    "item_condition",
                    "count"
                ),
                key = f"f2_expander_sql6_pie_chart_{item}",
                width = 280,
                height = 280
            )