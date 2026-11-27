from typing import Literal

WebhookAppointmentEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_APPOINTMENT_EVENT_DATA_NETWORK_VALUES: set[WebhookAppointmentEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_appointment_event_data_network(value: str) -> WebhookAppointmentEventDataNetwork:
    if value in WEBHOOK_APPOINTMENT_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_APPOINTMENT_EVENT_DATA_NETWORK_VALUES!r}")
