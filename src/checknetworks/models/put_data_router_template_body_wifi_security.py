from typing import Literal

PutDataRouterTemplateBodyWifiSecurity = Literal['wpa2', 'wpa2_wpa3', 'wpa3']

PUT_DATA_ROUTER_TEMPLATE_BODY_WIFI_SECURITY_VALUES: set[PutDataRouterTemplateBodyWifiSecurity] = { 'wpa2', 'wpa2_wpa3', 'wpa3',  }

def check_put_data_router_template_body_wifi_security(value: str) -> PutDataRouterTemplateBodyWifiSecurity:
    if value in PUT_DATA_ROUTER_TEMPLATE_BODY_WIFI_SECURITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUT_DATA_ROUTER_TEMPLATE_BODY_WIFI_SECURITY_VALUES!r}")
