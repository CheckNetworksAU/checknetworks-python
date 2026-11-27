from typing import Literal

PostProductOrdersNcasBodyInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

POST_PRODUCT_ORDERS_NCAS_BODY_INSTALLATION_WORKFORCE_VALUES: set[PostProductOrdersNcasBodyInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_post_product_orders_ncas_body_installation_workforce(value: str) -> PostProductOrdersNcasBodyInstallationWorkforce:
    if value in POST_PRODUCT_ORDERS_NCAS_BODY_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NCAS_BODY_INSTALLATION_WORKFORCE_VALUES!r}")
