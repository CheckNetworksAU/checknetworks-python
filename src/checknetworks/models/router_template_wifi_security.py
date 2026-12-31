from typing import Literal

RouterTemplateWifiSecurity = Literal['wpa2', 'wpa2_wpa3', 'wpa3']

ROUTER_TEMPLATE_WIFI_SECURITY_VALUES: set[RouterTemplateWifiSecurity] = { 'wpa2', 'wpa2_wpa3', 'wpa3',  }

def check_router_template_wifi_security(value: str) -> RouterTemplateWifiSecurity:
    if value in ROUTER_TEMPLATE_WIFI_SECURITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROUTER_TEMPLATE_WIFI_SECURITY_VALUES!r}")
