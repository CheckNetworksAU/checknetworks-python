from typing import Literal

CreateTrunkBodyMediaLocationFrom = Literal['caller', 'trunk']

CREATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES: set[CreateTrunkBodyMediaLocationFrom] = { 'caller', 'trunk',  }

def check_create_trunk_body_media_location_from(value: str) -> CreateTrunkBodyMediaLocationFrom:
    if value in CREATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES!r}")
