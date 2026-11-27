from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AddressMatch")



@_attrs_define
class AddressMatch:
    """ An address from our copy of G-NAF.

        Attributes:
            gnaf_id (None | str): The G-NAF address id (`address_detail_pid`). Pass it to `GET /nbn/address/search?gnaf=` to
                find the NBN location. Example: GANSW704508339.
            full_address (str):  Example: 12 SMITH STREET, PARRAMATTA NSW 2150.
            short_address (str):  Example: 12 SMITH ST, PARRAMATTA.
            road_number_1 (int | None):  Example: 12.
            road_number_2 (int | None): The end of a number range, such as 14 in 12-14.
            road_name (None | str):  Example: SMITH.
            road_type_code (None | str):  Example: STREET.
            locality_name (str):  Example: PARRAMATTA.
            state_territory_code (str):  Example: NSW.
            postcode (None | str):  Example: 2150.
            latitude (float | None):
            longitude (float | None):
            confidence (int | None): G-NAF's confidence in the address, from -1 to 2. 2 means three or more contributing
                sources agree.
            nbn_loc_id (None | str): The NBN location id, when we already know it. Example: LOC000123456789.
            opticomm_opc_id (None | str): The Opticomm property id, when the address is on Opticomm's network.
     """

    gnaf_id: None | str
    full_address: str
    short_address: str
    road_number_1: int | None
    road_number_2: int | None
    road_name: None | str
    road_type_code: None | str
    locality_name: str
    state_territory_code: str
    postcode: None | str
    latitude: float | None
    longitude: float | None
    confidence: int | None
    nbn_loc_id: None | str
    opticomm_opc_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        gnaf_id: None | str
        gnaf_id = self.gnaf_id

        full_address = self.full_address

        short_address = self.short_address

        road_number_1: int | None
        road_number_1 = self.road_number_1

        road_number_2: int | None
        road_number_2 = self.road_number_2

        road_name: None | str
        road_name = self.road_name

        road_type_code: None | str
        road_type_code = self.road_type_code

        locality_name = self.locality_name

        state_territory_code = self.state_territory_code

        postcode: None | str
        postcode = self.postcode

        latitude: float | None
        latitude = self.latitude

        longitude: float | None
        longitude = self.longitude

        confidence: int | None
        confidence = self.confidence

        nbn_loc_id: None | str
        nbn_loc_id = self.nbn_loc_id

        opticomm_opc_id: None | str
        opticomm_opc_id = self.opticomm_opc_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "gnafId": gnaf_id,
            "fullAddress": full_address,
            "shortAddress": short_address,
            "roadNumber1": road_number_1,
            "roadNumber2": road_number_2,
            "roadName": road_name,
            "roadTypeCode": road_type_code,
            "localityName": locality_name,
            "stateTerritoryCode": state_territory_code,
            "postcode": postcode,
            "latitude": latitude,
            "longitude": longitude,
            "confidence": confidence,
            "nbnLocId": nbn_loc_id,
            "opticommOpcId": opticomm_opc_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_gnaf_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gnaf_id = _parse_gnaf_id(d.pop("gnafId"))


        full_address = d.pop("fullAddress")

        short_address = d.pop("shortAddress")

        def _parse_road_number_1(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        road_number_1 = _parse_road_number_1(d.pop("roadNumber1"))


        def _parse_road_number_2(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        road_number_2 = _parse_road_number_2(d.pop("roadNumber2"))


        def _parse_road_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        road_name = _parse_road_name(d.pop("roadName"))


        def _parse_road_type_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        road_type_code = _parse_road_type_code(d.pop("roadTypeCode"))


        locality_name = d.pop("localityName")

        state_territory_code = d.pop("stateTerritoryCode")

        def _parse_postcode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        postcode = _parse_postcode(d.pop("postcode"))


        def _parse_latitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        latitude = _parse_latitude(d.pop("latitude"))


        def _parse_longitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        longitude = _parse_longitude(d.pop("longitude"))


        def _parse_confidence(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        confidence = _parse_confidence(d.pop("confidence"))


        def _parse_nbn_loc_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        nbn_loc_id = _parse_nbn_loc_id(d.pop("nbnLocId"))


        def _parse_opticomm_opc_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        opticomm_opc_id = _parse_opticomm_opc_id(d.pop("opticommOpcId"))


        address_match = cls(
            gnaf_id=gnaf_id,
            full_address=full_address,
            short_address=short_address,
            road_number_1=road_number_1,
            road_number_2=road_number_2,
            road_name=road_name,
            road_type_code=road_type_code,
            locality_name=locality_name,
            state_territory_code=state_territory_code,
            postcode=postcode,
            latitude=latitude,
            longitude=longitude,
            confidence=confidence,
            nbn_loc_id=nbn_loc_id,
            opticomm_opc_id=opticomm_opc_id,
        )


        address_match.additional_properties = d
        return address_match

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
