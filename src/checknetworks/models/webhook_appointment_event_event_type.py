from typing import Literal

WebhookAppointmentEventEventType = Literal['appointment.booked', 'appointment.cancelled', 'appointment.rescheduled']

WEBHOOK_APPOINTMENT_EVENT_EVENT_TYPE_VALUES: set[WebhookAppointmentEventEventType] = { 'appointment.booked', 'appointment.cancelled', 'appointment.rescheduled',  }

def check_webhook_appointment_event_event_type(value: str) -> WebhookAppointmentEventEventType:
    if value in WEBHOOK_APPOINTMENT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_APPOINTMENT_EVENT_EVENT_TYPE_VALUES!r}")
