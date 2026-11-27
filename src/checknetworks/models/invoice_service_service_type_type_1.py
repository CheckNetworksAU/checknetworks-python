from typing import Literal

InvoiceServiceServiceTypeType1 = Literal['data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user']

INVOICE_SERVICE_SERVICE_TYPE_TYPE_1_VALUES: set[InvoiceServiceServiceTypeType1] = { 'data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user',  }

def check_invoice_service_service_type_type_1(value: str) -> InvoiceServiceServiceTypeType1:
    if value in INVOICE_SERVICE_SERVICE_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INVOICE_SERVICE_SERVICE_TYPE_TYPE_1_VALUES!r}")
