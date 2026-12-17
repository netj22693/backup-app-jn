from typing import Literal
from Subpages.Universal.Universal_functions import extract_keys_map_them_to_list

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

class Sql5:

    def get_sql_query_specific_items(items: str) -> str:

        query = f"""
        SELECT * 
        FROM
            data_table_sql
        WHERE
            item_id IN({items})
        """

        return query


    def get_sql_query_avg_rating(
            data: dict,
            include_items_score_below_one: bool,
            include_without_reviews: bool,
            exclude_items_having_score_no_review: bool           
            ) -> str:


        # Item IDs
        no_score_no_review: list[str] = extract_keys_map_them_to_list(
            data["valid"]["no_score_no_review"]["items"]
            )

        score_and_review: list[str] = extract_keys_map_them_to_list(
            data["valid"]["score_and_review"]["items"]
        )

        score_below_one: list[str] = extract_keys_map_them_to_list(
            data["invalid"]["score_below_one"]["items"]
        )

        having_score_no_review: list[str] = extract_keys_map_them_to_list(
            data["invalid"]["having_score_no_review"]["items"]
        )


        # Default state. All toggles == False
        in_string = score_and_review

        # Extension based on conditions
        if include_items_score_below_one:
            in_string = in_string + score_below_one

        if include_without_reviews and not exclude_items_having_score_no_review:
            in_string = in_string + no_score_no_review + having_score_no_review   

        if include_without_reviews and exclude_items_having_score_no_review:
            in_string = in_string + no_score_no_review


        # String for SQL
        in_string = ", ".join(map(str, in_string))


        query =f"""
        SELECT
            category,
            count(*) as "count_items",
            avg(rating_score) as "average_rating",
            sum(rating_count) as "rating_count", 
            avg(rating_count) as "average_rating_count"
        FROM 
            data_table_sql
        
        WHERE 
            item_id IN({in_string})
           
        GROUP BY
            category
        """

        return query


class Sql6:
    
    def get_sql_query_item_condition_by_category(category: str | None = None) -> str:

        where_condition = (
            f"WHERE category = '{category}'"
            if category is not None
            else ""
        )

        query = f"""
        SELECT
            item_condition,
            count(*) as "count"
        
        FROM
            data_table_sql

        {where_condition}

        GROUP BY 
            item_condition

        ORDER BY
            count DESC
        """
        return query
