from typing import Literal

NfasProductOrderRequestOverlapPeriod = Literal['0', '4']

NFAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES: set[NfasProductOrderRequestOverlapPeriod] = { '0', '4',  }

def check_nfas_product_order_request_overlap_period(value: str) -> NfasProductOrderRequestOverlapPeriod:
    if value in NFAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NFAS_PRODUCT_ORDER_REQUEST_OVERLAP_PERIOD_VALUES!r}")
