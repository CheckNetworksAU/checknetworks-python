from typing import Literal

NwasProductOrderRequestOverlapPeriod = Literal['0', '4']

NWAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES: set[NwasProductOrderRequestOverlapPeriod] = { '0', '4',  }

def check_nwas_product_order_request_overlap_period(value: str) -> NwasProductOrderRequestOverlapPeriod:
    if value in NWAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES!r}")
