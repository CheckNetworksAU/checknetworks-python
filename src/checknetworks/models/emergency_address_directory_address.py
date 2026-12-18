from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.emergency_address_directory_address_state_type_1 import check_emergency_address_directory_address_state_type_1
from ..models.emergency_address_directory_address_state_type_1 import EmergencyAddressDirectoryAddressStateType1
from ..models.emergency_address_directory_address_state_type_2_type_1 import check_emergency_address_directory_address_state_type_2_type_1
from ..models.emergency_address_directory_address_state_type_2_type_1 import EmergencyAddressDirectoryAddressStateType2Type1
from ..models.emergency_address_directory_address_state_type_3_type_1 import check_emergency_address_directory_address_state_type_3_type_1
from ..models.emergency_address_directory_address_state_type_3_type_1 import EmergencyAddressDirectoryAddressStateType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmergencyAddressDirectoryAddress")



@_attrs_define
class EmergencyAddressDirectoryAddress:
    """ The address printed in directories. On an `LE` or `SA` listing that does not use the service address, `locality`,
    `state`, `postcode` and a `streetName` or `buildingProperty` are required.

        Attributes:
            same_as_service (bool | Unset):  Default: True.
            gnaf_pid (None | str | Unset): The `gnafId` of a `GET /addresses/search` result. Send it and it fills the
                directory address's street number, street name and type, locality, state and postcode from that address. It also
                sets `sameAsService` to false. It does neither if you send those fields beside it. An unknown PID answers `422`
                on this field.
            building_property (None | str | Unset):
            house_number (None | str | Unset):
            street_name (None | str | Unset):
            street_type (None | str | Unset):
            locality (None | str | Unset):
            state (EmergencyAddressDirectoryAddressStateType1 | EmergencyAddressDirectoryAddressStateType2Type1 |
                EmergencyAddressDirectoryAddressStateType3Type1 | None | Unset): The state or territory, in capitals, as for the
                service address.
            postcode (None | str | Unset):
     """

    same_as_service: bool | Unset = True
    gnaf_pid: None | str | Unset = UNSET
    building_property: None | str | Unset = UNSET
    house_number: None | str | Unset = UNSET
    street_name: None | str | Unset = UNSET
    street_type: None | str | Unset = UNSET
    locality: None | str | Unset = UNSET
    state: EmergencyAddressDirectoryAddressStateType1 | EmergencyAddressDirectoryAddressStateType2Type1 | EmergencyAddressDirectoryAddressStateType3Type1 | None | Unset = UNSET
    postcode: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        same_as_service = self.same_as_service

        gnaf_pid: None | str | Unset
        if isinstance(self.gnaf_pid, Unset):
            gnaf_pid = UNSET
        else:
            gnaf_pid = self.gnaf_pid

        building_property: None | str | Unset
        if isinstance(self.building_property, Unset):
            building_property = UNSET
        else:
            building_property = self.building_property

        house_number: None | str | Unset
        if isinstance(self.house_number, Unset):
            house_number = UNSET
        else:
            house_number = self.house_number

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

        locality: None | str | Unset
        if isinstance(self.locality, Unset):
            locality = UNSET
        else:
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

        postcode: None | str | Unset
        if isinstance(self.postcode, Unset):
            postcode = UNSET
        else:
            postcode = self.postcode


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if same_as_service is not UNSET:
            field_dict["sameAsService"] = same_as_service
        if gnaf_pid is not UNSET:
            field_dict["gnafPid"] = gnaf_pid
        if building_property is not UNSET:
            field_dict["buildingProperty"] = building_property
        if house_number is not UNSET:
            field_dict["houseNumber"] = house_number
        if street_name is not UNSET:
            field_dict["streetName"] = street_name
        if street_type is not UNSET:
            field_dict["streetType"] = street_type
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
        same_as_service = d.pop("sameAsService", UNSET)

        def _parse_gnaf_pid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gnaf_pid = _parse_gnaf_pid(d.pop("gnafPid", UNSET))


        def _parse_building_property(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        building_property = _parse_building_property(d.pop("buildingProperty", UNSET))


        def _parse_house_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_number = _parse_house_number(d.pop("houseNumber", UNSET))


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


        def _parse_locality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locality = _parse_locality(d.pop("locality", UNSET))


        def _parse_state(data: object) -> EmergencyAddressDirectoryAddressStateType1 | EmergencyAddressDirectoryAddressStateType2Type1 | EmergencyAddressDirectoryAddressStateType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = check_emergency_address_directory_address_state_type_1(data)



                return state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = check_emergency_address_directory_address_state_type_2_type_1(data)



                return state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = check_emergency_address_directory_address_state_type_3_type_1(data)



                return state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmergencyAddressDirectoryAddressStateType1 | EmergencyAddressDirectoryAddressStateType2Type1 | EmergencyAddressDirectoryAddressStateType3Type1 | None | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        def _parse_postcode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postcode = _parse_postcode(d.pop("postcode", UNSET))


        emergency_address_directory_address = cls(
            same_as_service=same_as_service,
            gnaf_pid=gnaf_pid,
            building_property=building_property,
            house_number=house_number,
            street_name=street_name,
            street_type=street_type,
            locality=locality,
            state=state,
            postcode=postcode,
        )


        emergency_address_directory_address.additional_properties = d
        return emergency_address_directory_address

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
