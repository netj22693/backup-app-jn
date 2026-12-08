from typing import Literal

class Sql1:
    sql_query_count_items_per_category = """
    SELECT
        category,
        count(*) as 'count' 
    FROM
        data_table_sql
    GROUP BY
        category
    ORDER BY 
        count DESC,
        category ASC
    """

    def get_sql_query_count_items_where_additional_service(is_present: bool) -> str:

        '''
        Count -> number of items 
        WHERE additional service
            - is present  
            - isn't present
        '''

        condition = (
            "IS NOT"
            if is_present
            else "="
        )
        
        query = f"""
        SELECT 
            additional_service,
            count(*) as 'count'
        FROM
            data_table_sql
        WHERE 
            additional_service {condition} 'None'   
        GROUP BY
            additional_service
        ORDER BY 
            count DESC
        """
        return query

class Sql2:
    def get_sql_query_boundary_item_total_price(boundary: Literal["min","max"]) -> str:

        '''
        - The most expensive (max) or cheapes (min) item based on total_price
        '''

        if boundary not in {"min","max"}:
            raise ValueError(f"Unsupported boundery")

        boundary_condition = (
            "DESC"
            if boundary == "max"
            else "ASC"
        )

        query = f"""
        SELECT
            item_id,
            brand,
            product,
            product_price + additional_service_price  as "total_price",
            product_price, 
            category, 
            additional_service,
            additional_service_price

        FROM
            data_table_sql
        
        WHERE 
            total_price = (
                SELECT
                   product_price + additional_service_price  as "total_price"
                FROM
                    data_table_sql
                ORDER BY
                    total_price {boundary_condition}
                LIMIT 1           
            )
        
        ORDER BY
            item_id
        """

        return query

    def get_sql_query_boundary_item_additional_service(
            boundary: Literal["min","max"],
            service: Literal["Extended warranty","Insurance"]
            ) -> str:

        '''
        - Item(s) with the most expensive (max) or the cheapest (min) additional service
        - SELECT in SELECT used to determin the boundary value and then apply it on the table
        - Returns: All items which has the min/max additional service price 
        '''

        if boundary not in {"min","max"} or service not in {"Extended warranty","Insurance"}:
            raise ValueError(f"Unsupported input")

        boundary_condition = (
            "DESC"
            if boundary == "max"
            else "ASC"
        )

        query = f"""
        SELECT
            item_id,
            brand,
            product,
            product_price + additional_service_price  as "total_price",
            product_price, 
            category, 
            additional_service,
            additional_service_price
        FROM
            data_table_sql
        WHERE
            additional_service = '{service}'
            AND  
            additional_service_price = (
                SELECT 
                    additional_service_price
                FROM 
                    data_table_sql
                WHERE
                    additional_service = '{service}'
                ORDER BY 
                    additional_service_price {boundary_condition}
                LIMIT 1
            )
            
        ORDER BY
            item_id
        """

        return query


class Sql3:
    def get_sql_query_ratio_sum_product_price_per_cateory(ratio_from: float)  -> str:

        query = f"""
        SELECT
            category,
            count(*) as "count",
            sum(product_price) as "sum_product_price",
            round(((sum(product_price)/{ratio_from})*100),2) as 'ratio'
        FROM
            data_table_sql
        GROUP BY
            category
        ORDER BY 
            count DESC,
            category ASC
        """
        
        return query    

    def get_sql_query_ratio_sum_total_price_per_category(ratio_from: float) -> str:

        query = f"""
        SELECT
            category,
            count(*) as 'count',
            sum(product_price + additional_service_price) as 'sum_total_price',
            round(((sum(product_price + additional_service_price)/'{ratio_from}')*100),2) as 'ratio'
        FROM
            data_table_sql
        GROUP BY
            category
        ORDER BY 
            count DESC, 
            category ASC
        """

        return query

    def get_sql_query_ratio_sum_additional_services_per_category(ratio_from: float) -> str:

        query = f"""
        SELECT
            category,
            count(*) as 'count',
            sum(additional_service_price) as 'sum_additional_service_price',
            round(((sum(additional_service_price)/'{ratio_from}')*100),2) as 'ratio'
        FROM
            data_table_sql
        GROUP BY
            category
        ORDER BY 
            count DESC, 
            category ASC
        """

        return query


class Sql4:
    sql_query_avg_product_price_per_category = """
    SELECT 
        category,
        count(product_price) as 'count',
        round(avg(product_price), 2) as 'average_product_price'
    FROM
        data_table_sql
    GROUP BY
        category
    HAVING 
        count(*) > 1
    ORDER BY 
        category ASC
    """

    sql_query_avg_product_price_including_additional_services = """
    SELECT 
        category,
        count(*) as 'count',
        round((sum(total_price))/count(*), 2) as 'average_product_price_including_additional_services',
        round((sum(total_price)/count(*) - avg(product_price)), 2) as 'delta'
    FROM
        data_table_sql
    GROUP BY
        category
    HAVING 
        count(*) > 1
    ORDER BY 
        category ASC
    """

    sql_query_avg_price_of_additional_services = """
    SELECT 
        additional_service, 
        count(*) as 'count',
        sum(additional_service_price) as 'sum_additional_service_price',
        round(sum(additional_service_price)/count(*), 2) as 'average_price_of_additional_services'
    FROM
        data_table_sql
    WHERE 
        additional_service != 'None'
    GROUP BY
        additional_service
    ORDER BY
        count(*) DESC
    """