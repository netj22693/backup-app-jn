from datetime import datetime

def xml_xsdatetime_to_python_datetime_and_string(date_input: str) -> dict[str, str]:

    '''
    - Time conventor specifically design for "xs:dateTime" XML Schema format
    
    - Flow: 
        - input(parsed value from XML [str])
        - format change [str] -> [datetime]
        - [datetime] -> formated [str]
    '''

    timestamp = datetime.fromisoformat(date_input)

    date = timestamp.strftime("%d-%b-%Y")
    time = timestamp.strftime("%H:%M")

    return {
        "original": timestamp,
        "date": date,
        "time": time
    }