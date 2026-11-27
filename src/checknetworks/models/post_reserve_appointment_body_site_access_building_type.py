from typing import Literal

PostReserveAppointmentBodySiteAccessBuildingType = Literal['ATM', 'Education', 'Gas Meter', 'Government Site', 'Industrial', 'Kiosk', 'Medical/Hospital', 'Multi Dwelling Unit', 'Payphone', 'Power Sub-Station', 'Residential', 'Shopping Centre', 'Single Dwelling Unit', 'Strip Shop', 'Transport']

POST_RESERVE_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES: set[PostReserveAppointmentBodySiteAccessBuildingType] = { 'ATM', 'Education', 'Gas Meter', 'Government Site', 'Industrial', 'Kiosk', 'Medical/Hospital', 'Multi Dwelling Unit', 'Payphone', 'Power Sub-Station', 'Residential', 'Shopping Centre', 'Single Dwelling Unit', 'Strip Shop', 'Transport',  }

def check_post_reserve_appointment_body_site_access_building_type(value: str) -> PostReserveAppointmentBodySiteAccessBuildingType:
    if value in POST_RESERVE_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES!r}")
