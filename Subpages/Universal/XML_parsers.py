from typing import BinaryIO
import xml.etree.ElementTree as ET
from xml.etree.ElementTree import Element


def get_xml_root(xml: BinaryIO):
    tree = ET.parse(xml)
    return tree.getroot()


def xml_data_parsing_mandatory_attribute(
        root: Element,
        xpath: str,
        attribute_name: str,
        data_type: type = str
        ) -> list:

    '''
    - Parsing mechanism for XML ATTRIBUTES  
    - The curren logic works, if attributes are MANDATORY in the XML
    - data_type: (str by XML nature) can be int, float ...
    '''

    values = []
    for element in root.findall(xpath):
        value = element.get(attribute_name)

        if data_type is not str:
            value = data_type(value)

        values.append(value)

    return values


def xml_data_parsing_optional_element(
        root: Element,
        xpath: str,
        optional_element: str,
        put_placeholder: bool = False,
        placeholder_value: str | None = None,
        single_value: bool = False,
        data_type: type = str,   
        ) -> list[str | int | float]:

    '''
    - Parsing mechanism extracting values from OPTIONAL XML sub-element

    - put_placeholder == True : 
        - if sub-element not present -> to put some value like "None", 0, "" into the list
        - to keep outcome list the same length no. sub-elements = no. elements

    - Outcome: list or value
    '''

    result = []

    for element in root.findall(xpath):
        found = element.find(optional_element)

        if found is None:
            if put_placeholder:
                result.append(placeholder_value)
            continue

        value = found.text

        if data_type is not str:
            value = data_type(value)

        result.append(value)

    if len(result) == 0:
        return None

    else:
        if single_value:
            return result[0]

    return result


def xml_data_parsing_mandatory_element(
        root: Element,
        xpath: str,
        data_type: type = str,
        single_value: bool = False
        ):

    '''
    - Parsing mechanism extracting values from XML element

    - Applicable for XML MANDATORY elements

    - data_type: (str by XML nature) can be int, float ...

    - Outcomes: 
        - List - when element multiple times in the structure
        - Value - when element once in the structure

    Convention:
        detail/product/price/with_vat

        xpath = detail/product/price
        tag_name = with_vat
    '''

    values = []
    for element in root.findall(xpath):
        values.append(element.text)

    if data_type is not str:
        values = list(map(data_type, values))

    if single_value:
        return values[0]

    return values

  
def xml_data_parsing_mandatory_element_conditional(
        root: Element,
        xpath_to_parent_element: str,
        xpath_to_condition_element: str,
        expected_value: str,
        xpath_to_parsing_data_from_element: str,
        data_type: type = str
        ) -> list:

    '''
    - Parsing mechanism extracting values from MANDATORY element
    - Using condition for appending
    '''

    values = []
    for element in root.findall(xpath_to_parent_element):
        condition_value = element.find(xpath_to_condition_element).text

        if condition_value == expected_value:
            value = element.find(xpath_to_parsing_data_from_element).text

            if data_type is not str:
                value = data_type(value)            

            values.append(value)

    return values

