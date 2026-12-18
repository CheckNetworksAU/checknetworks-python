from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.emergency_address_service_address_state import check_emergency_address_service_address_state
from ..models.emergency_address_service_address_state import EmergencyAddressServiceAddressState
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmergencyAddressServiceAddress")



@_attrs_define
class EmergencyAddressServiceAddress:
    """ Where the service is used. This is the address emergency services are sent to. Give a `streetName` or a
    `buildingProperty`.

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
            house_number_suffix (None | str | Unset):
            street_name (None | str | Unset):
            street_type (None | str | Unset):
            street_suffix (None | str | Unset):
            locality (str | Unset):
            state (EmergencyAddressServiceAddressState | Unset): The state or territory, in capitals. `OT` is the Other
                Territories (Jervis Bay, Christmas Island, the Cocos (Keeling) Islands and Norfolk Island). Any other value
                answers `422` on this field with "Choose the state." Example: QLD.
            postcode (str | Unset):  Example: 4000.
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
    state: EmergencyAddressServiceAddressState | Unset = UNSET
    postcode: str | Unset = UNSET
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

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        postcode = self.postcode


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

        _state = d.pop("state", UNSET)
        state: EmergencyAddressServiceAddressState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_emergency_address_service_address_state(_state)




        postcode = d.pop("postcode", UNSET)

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
