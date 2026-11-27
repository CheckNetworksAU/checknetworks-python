from typing import Literal

NwasProductOrderRequestInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User']

NWAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES: set[NwasProductOrderRequestInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User',  }

def check_nwas_product_order_request_installation_workforce(value: str) -> NwasProductOrderRequestInstallationWorkforce:
    if value in NWAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NWAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES!r}")
