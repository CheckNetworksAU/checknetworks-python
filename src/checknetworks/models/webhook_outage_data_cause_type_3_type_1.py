from typing import Literal

WebhookOutageDataCauseType3Type1 = Literal['equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld']

WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_3_TYPE_1_VALUES: set[WebhookOutageDataCauseType3Type1] = { 'equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld',  }

def check_webhook_outage_data_cause_type_3_type_1(value: str) -> WebhookOutageDataCauseType3Type1:
    if value in WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_3_TYPE_1_VALUES!r}")
