from typing import Literal

CreateEnterpriseEthernetOrderBodyTerm = Literal[24, 36]

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_TERM_VALUES: set[CreateEnterpriseEthernetOrderBodyTerm] = { 24, 36,  }

def check_create_enterprise_ethernet_order_body_term(value: int) -> CreateEnterpriseEthernetOrderBodyTerm:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_TERM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_TERM_VALUES!r}")
