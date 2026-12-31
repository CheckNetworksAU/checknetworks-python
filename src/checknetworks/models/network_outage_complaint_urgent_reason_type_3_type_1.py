from typing import Literal

NetworkOutageComplaintUrgentReasonType3Type1 = Literal['priority_assistance', 'safety_or_health_risk']

NETWORK_OUTAGE_COMPLAINT_URGENT_REASON_TYPE_3_TYPE_1_VALUES: set[NetworkOutageComplaintUrgentReasonType3Type1] = { 'priority_assistance', 'safety_or_health_risk',  }

def check_network_outage_complaint_urgent_reason_type_3_type_1(value: str) -> NetworkOutageComplaintUrgentReasonType3Type1:
    if value in NETWORK_OUTAGE_COMPLAINT_URGENT_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_COMPLAINT_URGENT_REASON_TYPE_3_TYPE_1_VALUES!r}")
