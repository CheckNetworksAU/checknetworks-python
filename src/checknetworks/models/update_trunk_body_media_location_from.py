from typing import Literal

UpdateTrunkBodyMediaLocationFrom = Literal['caller', 'trunk']

UPDATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES: set[UpdateTrunkBodyMediaLocationFrom] = { 'caller', 'trunk',  }

def check_update_trunk_body_media_location_from(value: str) -> UpdateTrunkBodyMediaLocationFrom:
    if value in UPDATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_BODY_MEDIA_LOCATION_FROM_VALUES!r}")
