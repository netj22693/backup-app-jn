import math 
from typing import Literal

def validate_slider_max_boundery(selected_max: int, slider_max: int) -> int:

    '''
    - Related to sliders
    - Function making a correction BEFORE query/value applied

    - Reason: If original value is float 299.99 -> Slider uses int 299 as the highest int -> This makes a correction before query  
    '''

    result = (
        selected_max + 1
        if selected_max == math.floor(slider_max)
        else selected_max
    )

    return result

def create_boundery_value_for_slider(
        data: int | float,
        boundery: Literal["min","max"]
        ) -> int:

        '''
        - Unified function for data preparation
        - Returns: int

        - (!) Important:
            - "max" also using .floor()
            - Reason: If value is 299.99 -> 299 because that is the highest int(!) value (not 300). If user would select 300 min & max, no result would be shown

            * Do not forget to use when filterin - validate_slider_max_boundery() 

        '''

        if boundery == "min":
            return math.floor(data.min())

        elif boundery == "max":
            return math.floor(data.max())

def validate_slider_inputs(min_value: int, max_value: int) -> bool:

    '''
    - Slider to be displayed: bool
    - Slider widget falls into error - it requires always to have min and max value inputs different
    - This is simple conditional logic, returning, if the slider should be displayed (preventing from widget error)
    '''

    if max_value == 0 or (min_value == max_value):
        return False

    else:
        return True