from typing import Literal

PatchAppointmentBodySiteAccessBuildingType = Literal['ATM', 'Education', 'Gas Meter', 'Government Site', 'Industrial', 'Kiosk', 'Medical/Hospital', 'Multi Dwelling Unit', 'Payphone', 'Power Sub-Station', 'Residential', 'Shopping Centre', 'Single Dwelling Unit', 'Strip Shop', 'Transport']

PATCH_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES: set[PatchAppointmentBodySiteAccessBuildingType] = { 'ATM', 'Education', 'Gas Meter', 'Government Site', 'Industrial', 'Kiosk', 'Medical/Hospital', 'Multi Dwelling Unit', 'Payphone', 'Power Sub-Station', 'Residential', 'Shopping Centre', 'Single Dwelling Unit', 'Strip Shop', 'Transport',  }

def check_patch_appointment_body_site_access_building_type(value: str) -> PatchAppointmentBodySiteAccessBuildingType:
    if value in PATCH_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_APPOINTMENT_BODY_SITE_ACCESS_BUILDING_TYPE_VALUES!r}")
