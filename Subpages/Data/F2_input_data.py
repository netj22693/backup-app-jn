from Subpages.Resources_ui import UiConfigAndIcons

# ===== UI =====

F2_UI_CONFIG = {
    "time_sleep": 1.2,
    "schema_validation": {
        "spinner": "Schema validation"
    },
    "invoice_validation_header_detail": {
        "spinner": "Value validation"
    },
    "invoice_validation_prices_vat": {
        "spinner": "Value validation"
    },  
    "invoice_validation_prices_vat_detail":{
        "spinner": "Value validation"
    }
}


# ===== UI & DF config related  =====

F2_SEGMENT_OPTIONS = {
    "s1": "Simple (VAT included)",
    "s2": "Simple (VAT excluded)",
    "r1": "Rating ★",
    "full": "Full overview"
}

# ===== DF config =====

'''
- Config file to keep all DFs unified across the F2 process
- DFs UI Tables, DFs for Charts, DF for SQL queries
'''

DECIMALS = "{:,.2f}"
SUFFIX = "without VAT"

DF_CONFIG = {

    # Helper column for charts - to be always hidden from UI DFs
    "brand_and_product_name": {
        "df": "Brand & Product name",
        "type": str,  
        "hide": {
            "s1": True,
            "s2": True,
            "r1": True,
            "full": True
        }              
    },

    # Regular columns
    "average_price_of_additional_services": {
        "df": "Avg additional service price",
        "format": DECIMALS,    
        "type": float            
    },
    "average_product_price": {
        "df": "Avg product price",
        "format": DECIMALS,    
        "type": float            
    },
    "average_product_price_including_additional_services": {
        "df": "Avg product price including additional services",
        "format": DECIMALS,    
        "type": float            
    },
    "average_rating": {
        "df": "Avg rating ★",
        "format": "{:,.1f}",    
        "type": float            
    },
    "average_rating_count": {
        "df": "Avg number of reviews",
        "format": "{:,.1f}",    
        "type": int            
    },
    "additional_service": {
        "df": "Additional service", 
        "type": str,
        "hide": {
            "r1": True
        }           
    },
    "additional_service_price": {
        "df": "Additional service price",
        "format": DECIMALS,    
        "type": float,
        "hide": {
            "s2": True,
            "r1": True
        }          
    },
    "additional_service_price_vat_excluded": {
        "df": f"Additional service price {SUFFIX}",
        "format": DECIMALS,    
        "type": float,
        "hide": {
            "s1": True,
            "r1": True, 
        }        
    },
    "brand": {
        "df": "Brand",
        "type": str            
    },
    "category": {
        "df": "Category" ,
        "type": str             
    },
    "count": {
        "df": "Count",
        "type": int         
    },
    "count_items": {
        "df": "Number of items",
        "type": int         
    },
    "delta": {
        "df": "Δ delta",
        "format": DECIMALS,    
        "type": float       
    },
    "item_id": {
        "df": "Item id",
        "type": int         
    },   
    "item_condition": {
        "df": "Item condition",
        "type": str,
        "hide": {
            "r1": True
        }            
    },    
    "product": {
        "df": "Product", 
        "type": str            
    },    
    "product_price": {
        "df": "Product price",
        "format": DECIMALS,
        "type": float,
        "hide": {
            "s2": True,
            "r1": True
        }    
    },
    "product_price_vat_excluded": {
        "df": f"Product price {SUFFIX}",
        "format": DECIMALS,
        "type": float,
        "hide": {
            "s1": True,
            "r1": True, 
        }   
    },
    "product_specification": {
        "df": "Product specification",
        "type": str
    },
    "ratio": {
        "df": "% ratio",
        "format": DECIMALS,
        "type": float  
    },
    "rating_count": {
        "df": "Reviews",
        "type": int,
        "hide": {
            "s1": True,
            "s2": True, 
        }   
    },
    "rating_score": {
        "df": "Rating ★",
        "format": "{:,.1f}",
        "type": float,
        "hide": {
            "s1": True,
            "s2": True, 
        }   
    },
    "sum_additional_service_price": {
        "df": "Sum additional service price",
        "format": DECIMALS,
        "type": float  
    },
    "sum_product_price": {
        "df": "Sum product price",
        "format": DECIMALS,
        "type": float  
    },
    "sum_total_price": {
        "df": "Sum total price",
        "format": DECIMALS,
        "type": float  
    },
    "total_price": {
        "df": "Total price",
        "format": DECIMALS,
        "type": float,
        "hide": {
            "s2": True,
            "r1": True
        }      
    },
    "total_price_vat_excluded": {
        "df": f"Total price {SUFFIX}",
        "format": DECIMALS,
        "type": float,
        "hide": {
            "s1": True,
            "r1": True, 
        }   
    },
    # DF Validation
    "vat_included": {
        "df": "VAT included",
        "format": DECIMALS,
        "type": float
    },
    "vat_excluded": {
        "df": "VAT excluded",
        "format": DECIMALS,
        "type": float
    },
    "vat_excluded_higher": {
        "df": "Higher",
        "type": str
    },
    "vat_excluded_equal": {
        "df": "Equal",
        "type": str
    },
}


# ===== XML and parsing related =====

XPATH = {

    # Full XML Path [0]
    # The rest is sub-paths

    "product_price": {
        0 : "invoice/detail/product/price/vat_included",
        1 : "detail/product/price/vat_included",
        2 : "product/price/vat_included" 
    },
    "additional_service_type": {
        0 : "invoice/detail/additional_service/type",
        1 : "detail/additional_service/type",
        2 : "additional_service/type"
    },
    "additional_service_price": {
        0 : "invoice/detail/additional_service/price/vat_included",
        1 : "detail/additional_service/price/vat_included",
        2 : "additional_service/price/vat_included"
    },
    "additional_service_price_vat_excluded": {
        0 : "invoice/detail/additional_service/price/vat_excluded",
        1 : "detail/additional_service/price/vat_excluded",
        2 : "additional_service/price/vat_excluded"
    }
}


F2_MAPPING_XML_TO_UI = {
    "payment_status": {
        "Paid": "Paid",
        "Pending": "Pending"
    },
    "country_code": {
        "AT": "Austria",
        "CZ": "Czechia",
        "DE": "Germany",
        "PL": "Poland",
        "SK": "Slovakia"
    },
    "category": {
        "Gaming": "Gaming",
        "Households": "Households",
        "MajorAppliances": "Major Appliances",
        "MobilePhones": "Mobile Phones",
        "PCsAndLaptops": "PC & Laptops",
        "Tablets": "Tablets",
        "TV": "TV"
    },
    "item_condition": {
        "New": "New",
        "OpenBox": "Open box",
        "Used": "Used"
    },
    "additional_service": {
        "None": "None",
        "ExtendedWarranty": "Extended warranty",
        "Insurance": "Insurance"
    },
    "currency": {
        "CZK": "Kč",
        "EUR": "€",
        # The dollar sign needs to be escaped to avoid UI issue
        # If there is 2x $ in one f-string -> issue
        "USD": r"\$"  
    }
}

# ===== Validation config =====

PAYMENT_VALIDATION_CONFIG = {

    "PAID_OK": {
        "toast": False
    },
    "PAID_BUT_PAYMENT_DAY_PROVIDED_OK": {
        "toast": True,
        "type": "info",
        "icon": UiConfigAndIcons.Toasts.info,
        "text": "The invoice is **Paid** but payment date was **unnecessarily** provided."
    },

    "PAID_BUT_PAYMENT_DAY_PROVIDED_IN_FUTURE": {
        "toast": True,
        "type": "warning",
        "icon": UiConfigAndIcons.Toasts.warning,
        "text": "The invoice is **Paid** but payment date was **unnecessararly** provided with date later than invoice creation."
    },


    "PENDING_OK": {
        "toast": True,
        "type": "info",
        "icon": UiConfigAndIcons.Toasts.info,
        "text": "The invoice payment state is **Pending**."
    },
    "PENDING_PAYMENT_DAY_NOT_VALID": {
        "toast": True,
        "type": "warning",
        "icon": UiConfigAndIcons.Toasts.warning,
        "text": "The invoice payment state is **Pending** but provided payment date is **not** valid (earlier date than invoice creation)."
    },
    "PENDING_MISSING_PAYMENT_DAY": {
        "toast": True,
        "type": "warning",
        "icon": UiConfigAndIcons.Toasts.warning,
        "text": "The invoice payment state is **Pending** but payment date was **not** provided."
    },
}


# ===== Transport company mapping / config ===== 

F2_TRANSPORT_COMPANY_CONFIG = {

    # If width not to be changed "width" : None

    "dhl": {
        "name": "DHL",
        "logo": "Pictures/Function_2/Transport_company/F2_logo_DHL.svg",
        "width": 120
    },
    "fedex": {
        "name": "FedEx",
        "logo": "Pictures/Function_2/Transport_company/F2_logo_Fedex.svg",
        "width": 100
    },
    "gls": {
        "name": "GLS",
        "logo": "Pictures/Function_2/Transport_company/F2_logo_GLS.svg",
        "width": 150
    },
    "packeta": {
        "name": "Packeta / Zásilkovna",
        "logo": "Pictures/Function_2/Transport_company/F2_logo_Packeta_Zasilkovna.svg",
        "width": 150
    },
    "ups": {
        "name": "UPS",
        "logo": "Pictures/Function_2/Transport_company/F2_logo_UPS.svg",
        "width": 60
    }
}