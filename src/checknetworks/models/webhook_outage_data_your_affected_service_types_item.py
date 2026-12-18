from typing import Literal

WebhookOutageDataYourAffectedServiceTypesItem = Literal['colocation', 'data', 'fax', 'hosted_pbx', 'mobile', 'platform', 'sms', 'teams', 'transit', 'voice']

WEBHOOK_OUTAGE_DATA_YOUR_AFFECTED_SERVICE_TYPES_ITEM_VALUES: set[WebhookOutageDataYourAffectedServiceTypesItem] = { 'colocation', 'data', 'fax', 'hosted_pbx', 'mobile', 'platform', 'sms', 'teams', 'transit', 'voice',  }

def check_webhook_outage_data_your_affected_service_types_item(value: str) -> WebhookOutageDataYourAffectedServiceTypesItem:
    if value in WEBHOOK_OUTAGE_DATA_YOUR_AFFECTED_SERVICE_TYPES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_YOUR_AFFECTED_SERVICE_TYPES_ITEM_VALUES!r}")
