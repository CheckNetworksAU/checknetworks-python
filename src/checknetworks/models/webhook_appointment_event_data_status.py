from typing import Literal

WebhookAppointmentEventDataStatus = Literal['Booked', 'Cancelled', 'Completed', 'Expired', 'Incomplete', 'InProgress', 'Reserved']

WEBHOOK_APPOINTMENT_EVENT_DATA_STATUS_VALUES: set[WebhookAppointmentEventDataStatus] = { 'Booked', 'Cancelled', 'Completed', 'Expired', 'Incomplete', 'InProgress', 'Reserved',  }

def check_webhook_appointment_event_data_status(value: str) -> WebhookAppointmentEventDataStatus:
    if value in WEBHOOK_APPOINTMENT_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_APPOINTMENT_EVENT_DATA_STATUS_VALUES!r}")
