from typing import Literal

PostProductOrdersNhasBodyInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

POST_PRODUCT_ORDERS_NHAS_BODY_INSTALLATION_WORKFORCE_VALUES: set[PostProductOrdersNhasBodyInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_post_product_orders_nhas_body_installation_workforce(value: str) -> PostProductOrdersNhasBodyInstallationWorkforce:
    if value in POST_PRODUCT_ORDERS_NHAS_BODY_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NHAS_BODY_INSTALLATION_WORKFORCE_VALUES!r}")
