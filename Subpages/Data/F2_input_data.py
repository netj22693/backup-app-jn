
F2_UI_CONFIG = {
    "time_sleep": 1.7,
    "schema_validation": {
        "spinner": "Schema validation"
    },
    "invoice_validation_total_sum": {
        "spinner": "Value validation"
    },
    "invoice_validation_total_sum_services": {
        "spinner": "Value validation"
    },   
}

# ===== DF config =====

'''
- Config file to keep all DFs unified across the F2 process
- DFs UI Tables, DFs for Charts, DF for SQL queries
'''

DECIMALS = "{:,.2f}"

DF_CONFIG = {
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
    "additional_service": {
        "df": "Additional service", 
        "type": str       
    },
    "additional_service_price": {
        "df": "Additional service price",
        "format": DECIMALS,    
        "type": float            
    },
    "category": {
        "df": "Category" ,
        "type": str             
    },
    "count": {
        "df": "Count",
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
    "product": {
        "df": "Product", 
        "type": str            
    },    
    "product_price": {
        "df": "Product price",
        "format": DECIMALS,
        "type": float  
    },
    "ratio": {
        "df": "% ratio",
        "format": DECIMALS,
        "type": float  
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
        "type": float  
    },
}