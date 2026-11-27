from typing import Literal

PostProductOrdersNwasBodyInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User']

POST_PRODUCT_ORDERS_NWAS_BODY_INSTALLATION_WORKFORCE_VALUES: set[PostProductOrdersNwasBodyInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User',  }

def check_post_product_orders_nwas_body_installation_workforce(value: str) -> PostProductOrdersNwasBodyInstallationWorkforce:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_INSTALLATION_WORKFORCE_VALUES!r}")
