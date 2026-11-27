from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FibreUpliftAddress")



@_attrs_define
class FibreUpliftAddress:
    """ 
        Attributes:
            lot_number (None | str | Unset): Lot Number
            road_number_1 (None | str | Unset): Road Number 1
            road_number_2 (None | str | Unset): Road Number 2
            road_name (str | Unset): Road Name
            road_type_code (str | Unset): Road Type Code
            road_suffix_code (None | str | Unset): Road Suffix Code
            locality_name (str | Unset): Locality Name
            postcode (str | Unset): Postcode
            state_territory_code (str | Unset): State Territory Code
            unit_type_code (None | str | Unset): Unit Type Code
            unit_number (None | str | Unset): Unit Number
            level_type_code (None | str | Unset): Level Type Code
            level_number (None | str | Unset): Level Number
            address_site_name (None | str | Unset): Address Site Name
            formatted_address_string (None | str | Unset): Formatted Address String
     """

    lot_number: None | str | Unset = UNSET
    road_number_1: None | str | Unset = UNSET
    road_number_2: None | str | Unset = UNSET
    road_name: str | Unset = UNSET
    road_type_code: str | Unset = UNSET
    road_suffix_code: None | str | Unset = UNSET
    locality_name: str | Unset = UNSET
    postcode: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    unit_type_code: None | str | Unset = UNSET
    unit_number: None | str | Unset = UNSET
    level_type_code: None | str | Unset = UNSET
    level_number: None | str | Unset = UNSET
    address_site_name: None | str | Unset = UNSET
    formatted_address_string: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        lot_number: None | str | Unset
        if isinstance(self.lot_number, Unset):
            lot_number = UNSET
        else:
            lot_number = self.lot_number

        road_number_1: None | str | Unset
        if isinstance(self.road_number_1, Unset):
            road_number_1 = UNSET
        else:
            road_number_1 = self.road_number_1

        road_number_2: None | str | Unset
        if isinstance(self.road_number_2, Unset):
            road_number_2 = UNSET
        else:
            road_number_2 = self.road_number_2

        road_name = self.road_name

        road_type_code = self.road_type_code

        road_suffix_code: None | str | Unset
        if isinstance(self.road_suffix_code, Unset):
            road_suffix_code = UNSET
        else:
            road_suffix_code = self.road_suffix_code

        locality_name = self.locality_name

        postcode = self.postcode

        state_territory_code = self.state_territory_code

        unit_type_code: None | str | Unset
        if isinstance(self.unit_type_code, Unset):
            unit_type_code = UNSET
        else:
            unit_type_code = self.unit_type_code

        unit_number: None | str | Unset
        if isinstance(self.unit_number, Unset):
            unit_number = UNSET
        else:
            unit_number = self.unit_number

        level_type_code: None | str | Unset
        if isinstance(self.level_type_code, Unset):
            level_type_code = UNSET
        else:
            level_type_code = self.level_type_code

        level_number: None | str | Unset
        if isinstance(self.level_number, Unset):
            level_number = UNSET
        else:
            level_number = self.level_number

        address_site_name: None | str | Unset
        if isinstance(self.address_site_name, Unset):
            address_site_name = UNSET
        else:
            address_site_name = self.address_site_name

        formatted_address_string: None | str | Unset
        if isinstance(self.formatted_address_string, Unset):
            formatted_address_string = UNSET
        else:
            formatted_address_string = self.formatted_address_string


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if road_number_1 is not UNSET:
            field_dict["roadNumber1"] = road_number_1
        if road_number_2 is not UNSET:
            field_dict["roadNumber2"] = road_number_2
        if road_name is not UNSET:
            field_dict["roadName"] = road_name
        if road_type_code is not UNSET:
            field_dict["roadTypeCode"] = road_type_code
        if road_suffix_code is not UNSET:
            field_dict["roadSuffixCode"] = road_suffix_code
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if state_territory_code is not UNSET:
            field_dict["stateTerritoryCode"] = state_territory_code
        if unit_type_code is not UNSET:
            field_dict["unitTypeCode"] = unit_type_code
        if unit_number is not UNSET:
            field_dict["unitNumber"] = unit_number
        if level_type_code is not UNSET:
            field_dict["levelTypeCode"] = level_type_code
        if level_number is not UNSET:
            field_dict["levelNumber"] = level_number
        if address_site_name is not UNSET:
            field_dict["addressSiteName"] = address_site_name
        if formatted_address_string is not UNSET:
            field_dict["formattedAddressString"] = formatted_address_string

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_lot_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_number = _parse_lot_number(d.pop("lotNumber", UNSET))


        def _parse_road_number_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        road_number_1 = _parse_road_number_1(d.pop("roadNumber1", UNSET))


        def _parse_road_number_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        road_number_2 = _parse_road_number_2(d.pop("roadNumber2", UNSET))


        road_name = d.pop("roadName", UNSET)

        road_type_code = d.pop("roadTypeCode", UNSET)

        def _parse_road_suffix_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        road_suffix_code = _parse_road_suffix_code(d.pop("roadSuffixCode", UNSET))


        locality_name = d.pop("localityName", UNSET)

        postcode = d.pop("postcode", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        def _parse_unit_type_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_type_code = _parse_unit_type_code(d.pop("unitTypeCode", UNSET))


        def _parse_unit_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_number = _parse_unit_number(d.pop("unitNumber", UNSET))


        def _parse_level_type_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level_type_code = _parse_level_type_code(d.pop("levelTypeCode", UNSET))


        def _parse_level_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level_number = _parse_level_number(d.pop("levelNumber", UNSET))


        def _parse_address_site_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_site_name = _parse_address_site_name(d.pop("addressSiteName", UNSET))


        def _parse_formatted_address_string(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formatted_address_string = _parse_formatted_address_string(d.pop("formattedAddressString", UNSET))


        fibre_uplift_address = cls(
            lot_number=lot_number,
            road_number_1=road_number_1,
            road_number_2=road_number_2,
            road_name=road_name,
            road_type_code=road_type_code,
            road_suffix_code=road_suffix_code,
            locality_name=locality_name,
            postcode=postcode,
            state_territory_code=state_territory_code,
            unit_type_code=unit_type_code,
            unit_number=unit_number,
            level_type_code=level_type_code,
            level_number=level_number,
            address_site_name=address_site_name,
            formatted_address_string=formatted_address_string,
        )


        fibre_uplift_address.additional_properties = d
        return fibre_uplift_address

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
