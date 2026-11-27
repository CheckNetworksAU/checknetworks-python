from typing import Literal

PostProductOrdersNwasBodyOverlapPeriod = Literal['0', '4']

POST_PRODUCT_ORDERS_NWAS_BODY_OVERLAP_PERIOD_VALUES: set[PostProductOrdersNwasBodyOverlapPeriod] = { '0', '4',  }

def check_post_product_orders_nwas_body_overlap_period(value: str) -> PostProductOrdersNwasBodyOverlapPeriod:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_OVERLAP_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_OVERLAP_PERIOD_VALUES!r}")
