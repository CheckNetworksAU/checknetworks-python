from typing import Literal

WebhookOutageDataCauseType2Type1 = Literal['equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld']

WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_2_TYPE_1_VALUES: set[WebhookOutageDataCauseType2Type1] = { 'equipment_fault', 'other', 'power_interruption', 'third_party_damage', 'unknown', 'withheld',  }

def check_webhook_outage_data_cause_type_2_type_1(value: str) -> WebhookOutageDataCauseType2Type1:
    if value in WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_CAUSE_TYPE_2_TYPE_1_VALUES!r}")
