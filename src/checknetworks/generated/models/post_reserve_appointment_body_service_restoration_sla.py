from typing import Literal

PostReserveAppointmentBodyServiceRestorationSLA = Literal['Enhanced - 12', 'Enhanced - 12 (24/7)', 'Enhanced - 8', 'Enhanced - 8 (24/7)', 'Standard']

POST_RESERVE_APPOINTMENT_BODY_SERVICE_RESTORATION_SLA_VALUES: set[PostReserveAppointmentBodyServiceRestorationSLA] = { 'Enhanced - 12', 'Enhanced - 12 (24/7)', 'Enhanced - 8', 'Enhanced - 8 (24/7)', 'Standard',  }

def check_post_reserve_appointment_body_service_restoration_sla(value: str) -> PostReserveAppointmentBodyServiceRestorationSLA:
    if value in POST_RESERVE_APPOINTMENT_BODY_SERVICE_RESTORATION_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_SERVICE_RESTORATION_SLA_VALUES!r}")
