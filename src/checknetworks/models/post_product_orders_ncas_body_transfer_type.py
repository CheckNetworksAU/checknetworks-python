from typing import Literal

PostProductOrdersNcasBodyTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

POST_PRODUCT_ORDERS_NCAS_BODY_TRANSFER_TYPE_VALUES: set[PostProductOrdersNcasBodyTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_post_product_orders_ncas_body_transfer_type(value: str) -> PostProductOrdersNcasBodyTransferType:
    if value in POST_PRODUCT_ORDERS_NCAS_BODY_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NCAS_BODY_TRANSFER_TYPE_VALUES!r}")
