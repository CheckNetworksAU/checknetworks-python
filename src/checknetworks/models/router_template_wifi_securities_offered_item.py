from typing import Literal

RouterTemplateWifiSecuritiesOfferedItem = Literal['wpa2', 'wpa2_wpa3', 'wpa3']

ROUTER_TEMPLATE_WIFI_SECURITIES_OFFERED_ITEM_VALUES: set[RouterTemplateWifiSecuritiesOfferedItem] = { 'wpa2', 'wpa2_wpa3', 'wpa3',  }

def check_router_template_wifi_securities_offered_item(value: str) -> RouterTemplateWifiSecuritiesOfferedItem:
    if value in ROUTER_TEMPLATE_WIFI_SECURITIES_OFFERED_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROUTER_TEMPLATE_WIFI_SECURITIES_OFFERED_ITEM_VALUES!r}")
