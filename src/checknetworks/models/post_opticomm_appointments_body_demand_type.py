from typing import Literal

PostOpticommAppointmentsBodyDemandType = Literal['Additional Install', 'Service Restoration', 'Single Truck Roll', 'Standard Install']

POST_OPTICOMM_APPOINTMENTS_BODY_DEMAND_TYPE_VALUES: set[PostOpticommAppointmentsBodyDemandType] = { 'Additional Install', 'Service Restoration', 'Single Truck Roll', 'Standard Install',  }

def check_post_opticomm_appointments_body_demand_type(value: str) -> PostOpticommAppointmentsBodyDemandType:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_DEMAND_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_DEMAND_TYPE_VALUES!r}")
