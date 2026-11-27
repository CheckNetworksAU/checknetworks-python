from typing import Literal

SetInvoiceGroupServicesBodyServicesItemServiceType = Literal['data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user']

SET_INVOICE_GROUP_SERVICES_BODY_SERVICES_ITEM_SERVICE_TYPE_VALUES: set[SetInvoiceGroupServicesBodyServicesItemServiceType] = { 'data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user',  }

def check_set_invoice_group_services_body_services_item_service_type(value: str) -> SetInvoiceGroupServicesBodyServicesItemServiceType:
    if value in SET_INVOICE_GROUP_SERVICES_BODY_SERVICES_ITEM_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_INVOICE_GROUP_SERVICES_BODY_SERVICES_ITEM_SERVICE_TYPE_VALUES!r}")
