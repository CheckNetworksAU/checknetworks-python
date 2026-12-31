from typing import Literal

GetUsageSummaryServiceTypeItem = Literal['data_service', 'fax_plan', 'number', 'residential_line', 'sms_sender', 'trunk', 'voice_application']

GET_USAGE_SUMMARY_SERVICE_TYPE_ITEM_VALUES: set[GetUsageSummaryServiceTypeItem] = { 'data_service', 'fax_plan', 'number', 'residential_line', 'sms_sender', 'trunk', 'voice_application',  }

def check_get_usage_summary_service_type_item(value: str) -> GetUsageSummaryServiceTypeItem:
    if value in GET_USAGE_SUMMARY_SERVICE_TYPE_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_USAGE_SUMMARY_SERVICE_TYPE_ITEM_VALUES!r}")
