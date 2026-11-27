from typing import Literal

NhasProductOrderRequestInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

NHAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES: set[NhasProductOrderRequestInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_nhas_product_order_request_installation_workforce(value: str) -> NhasProductOrderRequestInstallationWorkforce:
    if value in NHAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NHAS_PRODUCT_ORDER_REQUEST_INSTALLATION_WORKFORCE_VALUES!r}")
