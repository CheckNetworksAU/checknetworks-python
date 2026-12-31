from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.emergency_address_service_address_state_type_1 import check_emergency_address_service_address_state_type_1
from ..models.emergency_address_service_address_state_type_1 import EmergencyAddressServiceAddressStateType1
from ..models.emergency_address_service_address_state_type_2_type_1 import check_emergency_address_service_address_state_type_2_type_1
from ..models.emergency_address_service_address_state_type_2_type_1 import EmergencyAddressServiceAddressStateType2Type1
from ..models.emergency_address_service_address_state_type_3_type_1 import check_emergency_address_service_address_state_type_3_type_1
from ..models.emergency_address_service_address_state_type_3_type_1 import EmergencyAddressServiceAddressStateType3Type1
from ..models.emergency_address_service_address_usage_type_1 import check_emergency_address_service_address_usage_type_1
from ..models.emergency_address_service_address_usage_type_1 import EmergencyAddressServiceAddressUsageType1
from ..models.emergency_address_service_address_usage_type_2_type_1 import check_emergency_address_service_address_usage_type_2_type_1
from ..models.emergency_address_service_address_usage_type_2_type_1 import EmergencyAddressServiceAddressUsageType2Type1
from ..models.emergency_address_service_address_usage_type_3_type_1 import check_emergency_address_service_address_usage_type_3_type_1
from ..models.emergency_address_service_address_usage_type_3_type_1 import EmergencyAddressServiceAddressUsageType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmergencyAddressServiceAddress")



@_attrs_define
class EmergencyAddressServiceAddress:
    """ Where the service is used. This is the address emergency services are sent to. On an `AU` address, give a
    `streetName` or a `buildingProperty`. On an `NZ` address, give `houseNumber`, `streetName`, `locality` (the town or
    city), `postcode` and `usage`; a PO Box or private bag answers `422`.

        Attributes:
            gnaf_pid (None | str | Unset): The G-NAF address detail PID. It is the `gnafId` of a `GET /addresses/search`
                result. Send it on a create or an update and it fills every other service address field from that address, in
                the shape the IPND record needs. That covers building, unit, level, street number and suffix, street name and
                type, locality, state and postcode. The portal's address search does the same. A field you send beside it wins
                over the filled one. An unknown PID answers `422` on this field. The answer shows the filled address.
            building_type (None | str | Unset):
            building_number (None | str | Unset):
            building_number_suffix (None | str | Unset):
            floor_type (None | str | Unset):
            floor_number (None | str | Unset):
            building_property (None | str | Unset):
            building_location (None | str | Unset):
            house_number (None | str | Unset):
            house_number_suffix (None | str | Unset): On an `NZ` address, the street number's letter, one or two letters
                (`12A`).
            street_name (None | str | Unset): Up to 25 characters on an `AU` address, without its type. On an `NZ` address,
                the whole street name, up to 60 (`Queen Street`).
            street_type (None | str | Unset):
            street_suffix (None | str | Unset):
            locality (str | Unset): The suburb on an `AU` address; the town or city on an `NZ` one.
            state (EmergencyAddressServiceAddressStateType1 | EmergencyAddressServiceAddressStateType2Type1 |
                EmergencyAddressServiceAddressStateType3Type1 | None | Unset): The state or territory, in capitals. `OT` is the
                Other Territories (Jervis Bay, Christmas Island, the Cocos (Keeling) Islands and Norfolk Island). Any other
                value answers `422` on this field with "Choose the state." Required on an `AU` address; null on an `NZ` one.
                Example: QLD.
            postcode (str | Unset):  Example: 4000.
            unit (None | str | Unset): `NZ` only: the unit, flat or level (`Level 2`, `Flat 3`).
            suburb (None | str | Unset): `NZ` only: the suburb, where the address has one.
            premises_note (None | str | Unset): `NZ` only: the building, floor or tenancy, to help emergency services find
                the site.
            usage (EmergencyAddressServiceAddressUsageType1 | EmergencyAddressServiceAddressUsageType2Type1 |
                EmergencyAddressServiceAddressUsageType3Type1 | None | Unset): `NZ` only: always `nomadic`. We deliver every New
                Zealand service over the internet, so it can be used away from this address, and the register is told the
                caller's location may be uncertain. You don't choose it: a value you send is ignored, not refused. `null` on an
                Australian address.
     """

    gnaf_pid: None | str | Unset = UNSET
    building_type: None | str | Unset = UNSET
    building_number: None | str | Unset = UNSET
    building_number_suffix: None | str | Unset = UNSET
    floor_type: None | str | Unset = UNSET
    floor_number: None | str | Unset = UNSET
    building_property: None | str | Unset = UNSET
    building_location: None | str | Unset = UNSET
    house_number: None | str | Unset = UNSET
    house_number_suffix: None | str | Unset = UNSET
    street_name: None | str | Unset = UNSET
    street_type: None | str | Unset = UNSET
    street_suffix: None | str | Unset = UNSET
    locality: str | Unset = UNSET
    state: EmergencyAddressServiceAddressStateType1 | EmergencyAddressServiceAddressStateType2Type1 | EmergencyAddressServiceAddressStateType3Type1 | None | Unset = UNSET
    postcode: str | Unset = UNSET
    unit: None | str | Unset = UNSET
    suburb: None | str | Unset = UNSET
    premises_note: None | str | Unset = UNSET
    usage: EmergencyAddressServiceAddressUsageType1 | EmergencyAddressServiceAddressUsageType2Type1 | EmergencyAddressServiceAddressUsageType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        gnaf_pid: None | str | Unset
        if isinstance(self.gnaf_pid, Unset):
            gnaf_pid = UNSET
        else:
            gnaf_pid = self.gnaf_pid

        building_type: None | str | Unset
        if isinstance(self.building_type, Unset):
            building_type = UNSET
        else:
            building_type = self.building_type

        building_number: None | str | Unset
        if isinstance(self.building_number, Unset):
            building_number = UNSET
        else:
            building_number = self.building_number

        building_number_suffix: None | str | Unset
        if isinstance(self.building_number_suffix, Unset):
            building_number_suffix = UNSET
        else:
            building_number_suffix = self.building_number_suffix

        floor_type: None | str | Unset
        if isinstance(self.floor_type, Unset):
            floor_type = UNSET
        else:
            floor_type = self.floor_type

        floor_number: None | str | Unset
        if isinstance(self.floor_number, Unset):
            floor_number = UNSET
        else:
            floor_number = self.floor_number

        building_property: None | str | Unset
        if isinstance(self.building_property, Unset):
            building_property = UNSET
        else:
            building_property = self.building_property

        building_location: None | str | Unset
        if isinstance(self.building_location, Unset):
            building_location = UNSET
        else:
            building_location = self.building_location

        house_number: None | str | Unset
        if isinstance(self.house_number, Unset):
            house_number = UNSET
        else:
            house_number = self.house_number

        house_number_suffix: None | str | Unset
        if isinstance(self.house_number_suffix, Unset):
            house_number_suffix = UNSET
        else:
            house_number_suffix = self.house_number_suffix

        street_name: None | str | Unset
        if isinstance(self.street_name, Unset):
            street_name = UNSET
        else:
            street_name = self.street_name

        street_type: None | str | Unset
        if isinstance(self.street_type, Unset):
            street_type = UNSET
        else:
            street_type = self.street_type

        street_suffix: None | str | Unset
        if isinstance(self.street_suffix, Unset):
            street_suffix = UNSET
        else:
            street_suffix = self.street_suffix

        locality = self.locality

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

        postcode = self.postcode

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        suburb: None | str | Unset
        if isinstance(self.suburb, Unset):
            suburb = UNSET
        else:
            suburb = self.suburb

        premises_note: None | str | Unset
        if isinstance(self.premises_note, Unset):
            premises_note = UNSET
        else:
            premises_note = self.premises_note

        usage: None | str | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, str):
            usage = self.usage
        elif isinstance(self.usage, str):
            usage = self.usage
        elif isinstance(self.usage, str):
            usage = self.usage
        else:
            usage = self.usage


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if gnaf_pid is not UNSET:
            field_dict["gnafPid"] = gnaf_pid
        if building_type is not UNSET:
            field_dict["buildingType"] = building_type
        if building_number is not UNSET:
            field_dict["buildingNumber"] = building_number
        if building_number_suffix is not UNSET:
            field_dict["buildingNumberSuffix"] = building_number_suffix
        if floor_type is not UNSET:
            field_dict["floorType"] = floor_type
        if floor_number is not UNSET:
            field_dict["floorNumber"] = floor_number
        if building_property is not UNSET:
            field_dict["buildingProperty"] = building_property
        if building_location is not UNSET:
            field_dict["buildingLocation"] = building_location
        if house_number is not UNSET:
            field_dict["houseNumber"] = house_number
        if house_number_suffix is not UNSET:
            field_dict["houseNumberSuffix"] = house_number_suffix
        if street_name is not UNSET:
            field_dict["streetName"] = street_name
        if street_type is not UNSET:
            field_dict["streetType"] = street_type
        if street_suffix is not UNSET:
            field_dict["streetSuffix"] = street_suffix
        if locality is not UNSET:
            field_dict["locality"] = locality
        if state is not UNSET:
            field_dict["state"] = state
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if unit is not UNSET:
            field_dict["unit"] = unit
        if suburb is not UNSET:
            field_dict["suburb"] = suburb
        if premises_note is not UNSET:
            field_dict["premisesNote"] = premises_note
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_gnaf_pid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gnaf_pid = _parse_gnaf_pid(d.pop("gnafPid", UNSET))


        def _parse_building_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_type = _parse_building_type(d.pop("buildingType", UNSET))


        def _parse_building_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_number = _parse_building_number(d.pop("buildingNumber", UNSET))


        def _parse_building_number_suffix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_number_suffix = _parse_building_number_suffix(d.pop("buildingNumberSuffix", UNSET))


        def _parse_floor_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        floor_type = _parse_floor_type(d.pop("floorType", UNSET))


        def _parse_floor_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        floor_number = _parse_floor_number(d.pop("floorNumber", UNSET))


        def _parse_building_property(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_property = _parse_building_property(d.pop("buildingProperty", UNSET))


        def _parse_building_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_location = _parse_building_location(d.pop("buildingLocation", UNSET))


        def _parse_house_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_number = _parse_house_number(d.pop("houseNumber", UNSET))


        def _parse_house_number_suffix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_number_suffix = _parse_house_number_suffix(d.pop("houseNumberSuffix", UNSET))


        def _parse_street_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        street_name = _parse_street_name(d.pop("streetName", UNSET))


        def _parse_street_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        street_type = _parse_street_type(d.pop("streetType", UNSET))


        def _parse_street_suffix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        street_suffix = _parse_street_suffix(d.pop("streetSuffix", UNSET))


        locality = d.pop("locality", UNSET)

        def _parse_state(data: object) -> EmergencyAddressServiceAddressStateType1 | EmergencyAddressServiceAddressStateType2Type1 | EmergencyAddressServiceAddressStateType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = check_emergency_address_service_address_state_type_1(data)



                return state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = check_emergency_address_service_address_state_type_2_type_1(data)



                return state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = check_emergency_address_service_address_state_type_3_type_1(data)



                return state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmergencyAddressServiceAddressStateType1 | EmergencyAddressServiceAddressStateType2Type1 | EmergencyAddressServiceAddressStateType3Type1 | None | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        postcode = d.pop("postcode", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_suburb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suburb = _parse_suburb(d.pop("suburb", UNSET))


        def _parse_premises_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        premises_note = _parse_premises_note(d.pop("premisesNote", UNSET))


        def _parse_usage(data: object) -> EmergencyAddressServiceAddressUsageType1 | EmergencyAddressServiceAddressUsageType2Type1 | EmergencyAddressServiceAddressUsageType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_type_1 = check_emergency_address_service_address_usage_type_1(data)



                return usage_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_type_2_type_1 = check_emergency_address_service_address_usage_type_2_type_1(data)



                return usage_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_type_3_type_1 = check_emergency_address_service_address_usage_type_3_type_1(data)



                return usage_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmergencyAddressServiceAddressUsageType1 | EmergencyAddressServiceAddressUsageType2Type1 | EmergencyAddressServiceAddressUsageType3Type1 | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))


        emergency_address_service_address = cls(
            gnaf_pid=gnaf_pid,
            building_type=building_type,
            building_number=building_number,
            building_number_suffix=building_number_suffix,
            floor_type=floor_type,
            floor_number=floor_number,
            building_property=building_property,
            building_location=building_location,
            house_number=house_number,
            house_number_suffix=house_number_suffix,
            street_name=street_name,
            street_type=street_type,
            street_suffix=street_suffix,
            locality=locality,
            state=state,
            postcode=postcode,
            unit=unit,
            suburb=suburb,
            premises_note=premises_note,
            usage=usage,
        )


        emergency_address_service_address.additional_properties = d
        return emergency_address_service_address

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
