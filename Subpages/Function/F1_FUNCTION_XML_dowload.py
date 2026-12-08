import streamlit as st
from Subpages.Resources import Assets
from Subpages.Resources_ui import UiConfigAndIcons
from Subpages.Resources_ui_objects import render_previous_page, render_function_page
from Subpages.Dialog.APP_universal_dialog import display_download_complete_toast
from Subpages.Data.F1_F2_xml_structures import XML_SCENARIO_1, XML_SCENARIO_2, XML_SCENARIO_3

# ===== Config variables =====
SPACE = "&nbsp;&nbsp;"
HAPPY = "green"
UNHAPPY = "yellow"
NEUTRAL = "blue"
INFO = "grey"


# ======================== Screen part ==================================

st.write("# XML download")
''
''
st.write("- **Download of XMLs** to be used for parsing in **Function 2**")
''

st.write("""
- Various types of **Happy** and **Unhappy** scenarios
- The XMLs can be **customized** further (but needs to follow the XML Schema)
""")

''
''
tab1, tab2, tab3 = st.tabs([
    "1. Scenario",
	"2. Scenario",
	"3. Scenario"
])

# Option 1
with tab1:
    ''
    st.write(f"""
    - Overview:{SPACE}:{INFO}-badge[EUR €]{SPACE}:{INFO}-badge[Items: 18]{SPACE}:{INFO}-badge[Packeta / Zásilkovna]{SPACE}:{INFO}-badge[DE]{SPACE}:{HAPPY}-badge[Invoice: Paid]
    - Validation:{SPACE}:{HAPPY}-badge[Products]{SPACE}:{HAPPY}-badge[Additional services]{SPACE}:{HAPPY}-badge[Prices with VAT > without VAT]{SPACE}:{HAPPY}-badge[VAT number]  
    """)

    ''
    ''
    st.image("Pictures/Function_1/F1_S1_screen.svg")

    ''
    ''
    with st.expander(
        "Show XML structure - code",
        icon=UiConfigAndIcons.Expanders.code_structure
        ):
        st.code(XML_SCENARIO_1, language= 'xml', line_numbers=True, height=700)

    if st.download_button(
        "Download",
        data = XML_SCENARIO_1,
        file_name="F2_XML_Scenario_1.xml",
        icon=UiConfigAndIcons.Buttons.download
        ):
        display_download_complete_toast()


# Option 2
with tab2:
    ''
    st.write(f"""
    - Overview:{SPACE}:{INFO}-badge[EUR €]{SPACE}:{INFO}-badge[Items: 19]{SPACE}:{INFO}-badge[DHL]{SPACE}:{INFO}-badge[DE]{SPACE}:{HAPPY}-badge[Invoice: Paid]
    - Validation:{SPACE}:{HAPPY}-badge[Products]{SPACE}:{HAPPY}-badge[Additional services]{SPACE}:{HAPPY}-badge[Prices with VAT > without VAT]{SPACE}:{UNHAPPY}-badge[VAT number]  
    """)

    ''
    ''
    st.image("Pictures/Function_1/F1_S2_screen.svg")

    ''
    ''
    with st.expander(
        "Show XML structure - code",
        icon=UiConfigAndIcons.Expanders.code_structure
        ):
        st.code(XML_SCENARIO_2, language= 'xml', line_numbers=True, height=700)

    if st.download_button(
        "Download",
        data = XML_SCENARIO_2,
        file_name="F2_XML_Scenario_2.xml",
        icon=UiConfigAndIcons.Buttons.download
        ):
        display_download_complete_toast()


# Option 3
with tab3:
    ''
    st.write(f"""
    - Overview:{SPACE}:{INFO}-badge[CZK Kč]{SPACE}:{INFO}-badge[Items: 25]{SPACE}:{INFO}-badge[FedEx]{SPACE}:{INFO}-badge[CZ]{SPACE}:{NEUTRAL}-badge[Invoice: Pending]
    - Validation:{SPACE}:{HAPPY}-badge[Products]{SPACE}:{UNHAPPY}-badge[Additional services]{SPACE}:{HAPPY}-badge[Prices with VAT > without VAT]{SPACE}:{UNHAPPY}-badge[VAT number]  
    """)

    ''
    ''
    st.image("Pictures/Function_1/F1_S3_screen.svg")

    ''
    ''
    with st.expander(
        "Show XML structure - code",
        icon=UiConfigAndIcons.Expanders.code_structure
        ):
        st.code(XML_SCENARIO_3, language= 'xml', line_numbers=True, height=700)

    if st.download_button(
        "Download",
        data = XML_SCENARIO_3,
        file_name="F2_XML_Scenario_3.xml",
        icon=UiConfigAndIcons.Buttons.download
        ):
        display_download_complete_toast()



# ===== Page navigation at the bottom ======
''
''
''
''
st.write("-------")

render_function_page(
    label = "Go to: Function 2",
	page= Assets.Paths.Function.f2    
)

render_previous_page(
    page= Assets.Paths.Description.f1_f2_xml_xsd
)