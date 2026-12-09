import streamlit as st
from Subpages.Dialog.APP_universal_dialog import display_download_complete_toast
from Subpages.Data.F1_F2_xml_structures import XML_SCHEMA, XSD_STRUCTURE_RULES_HEADER, XSD_STRUCTURE_RULES_DETAIL
from Subpages.Resources import Assets
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_previous_page, render_function_page


st.write("# XML Schema")
''
''

st.write(
"""
Description of XML structure & XML Schema used in
- **Function 1**: Download XML file
- **Function 2**: Parse data from the XML
"""
)

st.write("----")
st.write("##### Diagram:")

''
st.write("""
The XML is split into 2 main segments:
""")

st.write("""
- **header** - only one time in the message -> a summary of the invoice  
- **detail** - multiple segments -> reflecting line/ product information
""")

''
''
''        
st.image(
    "Pictures/Function_2/F1_F2_XML_high_level_v4.svg",
    width = 380      
    )


''
''
tab1, tab2, tab3, tab4 = st.tabs([
	"Header",
	"Detail",
    "Notation",
    "Message definition"
])


with tab1:
    st.image("Pictures/Function_2/F1_F2_XML_header_v5.svg")
   
    with st.expander(
        "XML Schema structure rules - **header**",
        icon= UiConfigAndIcons.Expanders.code_structure
        ):
        st.code(
            XSD_STRUCTURE_RULES_HEADER,
            language= 'xml',
            line_numbers=True,
            height=400
            )


with tab2:
    st.image("Pictures/Function_2/F1_F2_XML_detail_v4.svg")
      
    with st.expander(
        "XML Schema structure rules - **detail**",
        icon= UiConfigAndIcons.Expanders.code_structure
        ):
            st.code(
                XSD_STRUCTURE_RULES_DETAIL,
                language= 'xml',
                line_numbers=True,
                height=400
                )


with tab3:
    st.image("Pictures/Function_2/F1_F2_XML_notation_v2.svg")


with tab4:
    st.image("Pictures/Function_2/F2_XML_layout_table_v3.png")


with st.expander(
    "XML Schema - **full**",
    icon= UiConfigAndIcons.Expanders.code_structure
    ):
    st.code(
        XML_SCHEMA,
        language= 'xml',
        line_numbers=True,
        height=400
        )


st.write("------")

st.write("##### Validation XML against XML Schema")
''
st.write("""
- **Key step** when F2 is executed
- The application validates uploaded XML using **rules defined in the XML Schema**
- **Preventing from code crash** caused by incorrect data 
""")

''
''
st.image(Assets.Images.f2_xml_xsd_validation)

''
st.write("------")


# Download of XSD
st.write("##### Download of the XML Schema:")
''
''


st.write("- Format .xsd")
st.download_button(
    "Download",
    data = XML_SCHEMA,
    file_name="XML_Schema_F2.xsd",
    icon= UiConfigAndIcons.Buttons.download,
    on_click= display_download_complete_toast
    )

''
''
st.write("- Format .txt")  
st.download_button(
    "Download",
    data = XML_SCHEMA,
    file_name="XML_Schema_F2.txt",
    icon=  UiConfigAndIcons.Buttons.download,
    on_click= display_download_complete_toast
    )


# How to pair XSD with XML
''
''
with st.expander(
	"Pair XML with XML Schema",
	icon=  UiConfigAndIcons.Expanders.help_additional_info
	):

    st.write("1) Download XML Schema **.xsd**")
    ''
    st.write("2) Open XML file in your data editor")
    ''
    st.image("Pictures/V2_pictures/Altova notepad.png")
    ''
    st.write("3) Extend the XML root element <invoice> by the following:")
    ''
    st.image("Pictures/V2_pictures/root extended.png")
    ''
    st.write("""
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="*location of your XSD file*">
    """)

    ''
    st.write("4) **The XML is paired with the XML Schema**")
    ''
    st.write("5) You can do the validation and control you follow predefined rules in the XML Schema")
    ''
    st.image("Pictures/V2_pictures/validation xsd final_2.png")
    ''
    st.write("6) Once no error detected, you can upload it")
    ''
    st.image("Pictures/V2_pictures/no error.png")

# ===== Page navigation at the bottom ======
''
''
st.write("-------")

render_function_page(
    label= "Go to: Function 1",
	page= Assets.Paths.Function.f1        
)

render_previous_page(page= Assets.Paths.Description.f1_f2)


