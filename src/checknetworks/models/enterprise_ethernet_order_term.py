from typing import Literal

EnterpriseEthernetOrderTerm = Literal[24, 36]

ENTERPRISE_ETHERNET_ORDER_TERM_VALUES: set[EnterpriseEthernetOrderTerm] = { 24, 36,  }

def check_enterprise_ethernet_order_term(value: int) -> EnterpriseEthernetOrderTerm:
    if value in ENTERPRISE_ETHERNET_ORDER_TERM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_TERM_VALUES!r}")
