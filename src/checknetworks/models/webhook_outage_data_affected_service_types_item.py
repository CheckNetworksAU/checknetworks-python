from typing import Literal

WebhookOutageDataAffectedServiceTypesItem = Literal['fax', 'fixed_broadband', 'fixed_phone', 'fixed_wireless', 'fttb', 'fttc', 'fttn', 'fttp', 'hfc', 'hosted_pbx', 'microsoft_teams', 'mobile_data', 'mobile_voice', 'nbn_fixed_wireless_broadband', 'nbn_voice_only', 'portals_api', 'satellite', 'satellite_broadband', 'satellite_voice', 'sms']

WEBHOOK_OUTAGE_DATA_AFFECTED_SERVICE_TYPES_ITEM_VALUES: set[WebhookOutageDataAffectedServiceTypesItem] = { 'fax', 'fixed_broadband', 'fixed_phone', 'fixed_wireless', 'fttb', 'fttc', 'fttn', 'fttp', 'hfc', 'hosted_pbx', 'microsoft_teams', 'mobile_data', 'mobile_voice', 'nbn_fixed_wireless_broadband', 'nbn_voice_only', 'portals_api', 'satellite', 'satellite_broadband', 'satellite_voice', 'sms',  }

def check_webhook_outage_data_affected_service_types_item(value: str) -> WebhookOutageDataAffectedServiceTypesItem:
    if value in WEBHOOK_OUTAGE_DATA_AFFECTED_SERVICE_TYPES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_AFFECTED_SERVICE_TYPES_ITEM_VALUES!r}")
