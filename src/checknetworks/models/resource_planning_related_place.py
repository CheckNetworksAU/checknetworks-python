from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ResourcePlanningRelatedPlace")



@_attrs_define
class ResourcePlanningRelatedPlace:
    """ The geographic address / place the location resolves to.

        Attributes:
            id (str | Unset): Location reference.
            formatted_address (str | Unset): Full formatted address string.
            geographic_datum (str | Unset): Geodetic datum for the coordinates (e.g. GDA94).
            latitude (str | Unset): Latitude of the location.
            longitude (str | Unset): Longitude of the location.
            locality_name (str | Unset): Suburb / locality.
            lot_number (str | Unset): Lot number.
            postcode (str | Unset): Postcode.
            road_name (str | Unset): Road name.
            road_number_1 (str | Unset): Road number.
            road_type_code (str | Unset): Road-type code (e.g. ST).
            state_territory_code (str | Unset): State / territory code.
            referred_type (str | Unset): Referred type of the related place (e.g. GeographicAddress).
     """

    id: str | Unset = UNSET
    formatted_address: str | Unset = UNSET
    geographic_datum: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    lot_number: str | Unset = UNSET
    postcode: str | Unset = UNSET
    road_name: str | Unset = UNSET
    road_number_1: str | Unset = UNSET
    road_type_code: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        formatted_address = self.formatted_address

        geographic_datum = self.geographic_datum

        latitude = self.latitude

        longitude = self.longitude

        locality_name = self.locality_name

        lot_number = self.lot_number

        postcode = self.postcode

        road_name = self.road_name

        road_number_1 = self.road_number_1

        road_type_code = self.road_type_code

        state_territory_code = self.state_territory_code

        referred_type = self.referred_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if formatted_address is not UNSET:
            field_dict["formattedAddress"] = formatted_address
        if geographic_datum is not UNSET:
            field_dict["geographicDatum"] = geographic_datum
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if road_name is not UNSET:
            field_dict["roadName"] = road_name
        if road_number_1 is not UNSET:
            field_dict["roadNumber1"] = road_number_1
        if road_type_code is not UNSET:
            field_dict["roadTypeCode"] = road_type_code
        if state_territory_code is not UNSET:
            field_dict["stateTerritoryCode"] = state_territory_code
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        formatted_address = d.pop("formattedAddress", UNSET)

        geographic_datum = d.pop("geographicDatum", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        locality_name = d.pop("localityName", UNSET)

        lot_number = d.pop("lotNumber", UNSET)

        postcode = d.pop("postcode", UNSET)

        road_name = d.pop("roadName", UNSET)

        road_number_1 = d.pop("roadNumber1", UNSET)

        road_type_code = d.pop("roadTypeCode", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        resource_planning_related_place = cls(
            id=id,
            formatted_address=formatted_address,
            geographic_datum=geographic_datum,
            latitude=latitude,
            longitude=longitude,
            locality_name=locality_name,
            lot_number=lot_number,
            postcode=postcode,
            road_name=road_name,
            road_number_1=road_number_1,
            road_type_code=road_type_code,
            state_territory_code=state_territory_code,
            referred_type=referred_type,
        )


        resource_planning_related_place.additional_properties = d
        return resource_planning_related_place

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
