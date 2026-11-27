from typing import Literal

NcasProductOrderRequestInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

NCAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES: set[NcasProductOrderRequestInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_ncas_product_order_request_installation_workforce(value: str) -> NcasProductOrderRequestInstallationWorkforce:
    if value in NCAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NCAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES!r}")
