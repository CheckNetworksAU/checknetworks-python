from typing import Literal

WebhookOutageDataCauseType1 = Literal['equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld']

WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_1_VALUES: set[WebhookOutageDataCauseType1] = { 'equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld',  }

def check_webhook_outage_data_cause_type_1(value: str) -> WebhookOutageDataCauseType1:
    if value in WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_1_VALUES!r}")
