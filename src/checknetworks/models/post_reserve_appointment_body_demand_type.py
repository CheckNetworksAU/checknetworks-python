from typing import Literal

PostReserveAppointmentBodyDemandType = Literal['Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install']

POST_RESERVE_APPOINTMENT_BODY_DEMAND_TYPE_VALUES: set[PostReserveAppointmentBodyDemandType] = { 'Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install',  }

def check_post_reserve_appointment_body_demand_type(value: str) -> PostReserveAppointmentBodyDemandType:
    if value in POST_RESERVE_APPOINTMENT_BODY_DEMAND_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_DEMAND_TYPE_VALUES!r}")
