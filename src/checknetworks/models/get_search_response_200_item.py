from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetSearchResponse200Item")



@_attrs_define
class GetSearchResponse200Item:
    """ 
        Attributes:
            id (str | Unset): NBN Location ID
            href (str | Unset): Link to this address, `/nbn/address/{locId}`, on this API. Present only when the carrier
                sent a link.
            formatted_address (str | Unset): Human-readable single-line form of the address. Example: Lot 708 16 De Vecchi
                Cl, Edmonton, QLD.
            lot_number (str | Unset): The Lot number is a reference number allocated to a property for subdivision
                administration purposes prior to road numbering.

                Usage: Where an official Road number has not been assigned, this field may be used for postal purposes as well
                as the physical identification of an address site.
            plan_number (str | Unset): The deposited plan number allocated to a property for subdivision administration
                purposes prior to road numbering in addition to the Lot number.
            road_number_1 (str | Unset): Identifies the number of the address in the road or thoroughfare and for a ranged
                address is the start number.
                The data element may include an alphabetic prefix. The data element may include an alphabetic suffix.
            road_number_2 (str | Unset): Identifies the last number for a ranged address in the road or thoroughfare.
                The data element may include an alphabetic prefix. The data element may include an alphabetic suffix.
                This data element is used for ranged street numbers otherwise it is left blank.
            road_name (str | Unset): The name of the road/thoroughfare applicable to the address site or complex.
                Only the road name should be stored in this data element.
            road_type_code (str | Unset): The abbreviation code used to distinguish the type of road/thoroughfare applicable
                to the address site/complex.
            road_suffix_code (str | Unset): The abbreviation code used to represent the suffix of road/thoroughfare
                applicable to the address site/complex.
            locality_name (str | Unset): The name of the locality/suburb of the address.
            postcode (str | Unset): The Australian numeric descriptor for a postal delivery area, aligned with locality,
                suburb or place

                *Mandatory if stateTerritoryCode not provided
            state_territory_code (str | Unset): The State or Territory code of the address.

                *Mandatory if postcode not provided
            gnaf_id (str | Unset): Geocoded National Address File (GNAF) ID
            country (str | Unset): Country of the address. Always "Australia".
            secondary_complex_name (str | Unset): Name associated with a building or area within a complex site.
                This data element may represent the name given to an entire building within an address site that has its own
                separate address.
            unit_type_code (str | Unset): Sub dwelling unit type code.
                Within a complex, an abbreviation used to distinguish the type of an address found within a building / sub-
                complex or marina.
            unit_number (str | Unset): Sub-dwelling unit number.
                Within a complex, a number used to distinguish an address found within a building / sub-complex or marina.
                The data element may include a leading alphabetic prefix. The data element may include a trailing alphabetic
                suffix.
            level_type_code (str | Unset): Within a complex, an abbreviation used to distinguish the floor or level of a
                multi-storey building/sub-complex.
            level_number (str | Unset): Within a complex, the number of the floor or level of a multi-storey building/ sub-
                complex.
                The data element may include a leading alphabetic prefix. The data element may include a trailing alphabetic
                suffix.
            address_site_name (str | Unset): Synonyms: Building property name, Primary Complex name

                The official place name or culturally accepted common usage name for an address site, including the name of a
                building, homestead, building complex, agricultural property, park or unbounded address site. This data element
                represents the name given to an entire building or address site
            complex_road_number_1 (str | Unset): Within a complex, identifies the number of the address in the road or
                thoroughfare and for a ranged address is the start number.
            complex_road_number_2 (str | Unset): Within a complex, identifies the last number for a ranged address in the
                road or thoroughfare.
            complex_road_name (str | Unset): Within a complex, the name of the road /thoroughfare of the address. Within a
                Road name it is possible to find what appears to be a Road type (eg. The Boulevard).
                It is also possible to have a null Road type.
            complex_road_type_code (str | Unset): Within a complex, an abbreviation used to distinguish the type of road /
                thoroughfare of the address.
            complex_road_suffix_code (str | Unset): Within a complex, an abbreviation representing the suffix of the road/
                thoroughfare of the address.
            location_descriptor (str | Unset): Additional descriptor that further identifies the location.
            geographic_datum (str | Unset): Geographic datum of the address.
            latitude (str | Unset): Geographic latitude coordinate of the address, as a decimal string. Example:
                -17.02266881.
            longitude (str | Unset): Geographic longitude coordinate of the address, as a decimal string. Example:
                145.72657907.
            rank (float | Unset): How well this result matches the initial search, as a number between 0 and 100. A higher
                rank represents a better match. Only present when the `rankResults` parameter is true.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    formatted_address: str | Unset = UNSET
    lot_number: str | Unset = UNSET
    plan_number: str | Unset = UNSET
    road_number_1: str | Unset = UNSET
    road_number_2: str | Unset = UNSET
    road_name: str | Unset = UNSET
    road_type_code: str | Unset = UNSET
    road_suffix_code: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    postcode: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    gnaf_id: str | Unset = UNSET
    country: str | Unset = UNSET
    secondary_complex_name: str | Unset = UNSET
    unit_type_code: str | Unset = UNSET
    unit_number: str | Unset = UNSET
    level_type_code: str | Unset = UNSET
    level_number: str | Unset = UNSET
    address_site_name: str | Unset = UNSET
    complex_road_number_1: str | Unset = UNSET
    complex_road_number_2: str | Unset = UNSET
    complex_road_name: str | Unset = UNSET
    complex_road_type_code: str | Unset = UNSET
    complex_road_suffix_code: str | Unset = UNSET
    location_descriptor: str | Unset = UNSET
    geographic_datum: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    rank: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        formatted_address = self.formatted_address

        lot_number = self.lot_number

        plan_number = self.plan_number

        road_number_1 = self.road_number_1

        road_number_2 = self.road_number_2

        road_name = self.road_name

        road_type_code = self.road_type_code

        road_suffix_code = self.road_suffix_code

        locality_name = self.locality_name

        postcode = self.postcode

        state_territory_code = self.state_territory_code

        gnaf_id = self.gnaf_id

        country = self.country

        secondary_complex_name = self.secondary_complex_name

        unit_type_code = self.unit_type_code

        unit_number = self.unit_number

        level_type_code = self.level_type_code

        level_number = self.level_number

        address_site_name = self.address_site_name

        complex_road_number_1 = self.complex_road_number_1

        complex_road_number_2 = self.complex_road_number_2

        complex_road_name = self.complex_road_name

        complex_road_type_code = self.complex_road_type_code

        complex_road_suffix_code = self.complex_road_suffix_code

        location_descriptor = self.location_descriptor

        geographic_datum = self.geographic_datum

        latitude = self.latitude

        longitude = self.longitude

        rank = self.rank


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if formatted_address is not UNSET:
            field_dict["formattedAddress"] = formatted_address
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if plan_number is not UNSET:
            field_dict["planNumber"] = plan_number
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
        if gnaf_id is not UNSET:
            field_dict["gnafId"] = gnaf_id
        if country is not UNSET:
            field_dict["country"] = country
        if secondary_complex_name is not UNSET:
            field_dict["secondaryComplexName"] = secondary_complex_name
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
        if complex_road_number_1 is not UNSET:
            field_dict["complexRoadNumber1"] = complex_road_number_1
        if complex_road_number_2 is not UNSET:
            field_dict["complexRoadNumber2"] = complex_road_number_2
        if complex_road_name is not UNSET:
            field_dict["complexRoadName"] = complex_road_name
        if complex_road_type_code is not UNSET:
            field_dict["complexRoadTypeCode"] = complex_road_type_code
        if complex_road_suffix_code is not UNSET:
            field_dict["complexRoadSuffixCode"] = complex_road_suffix_code
        if location_descriptor is not UNSET:
            field_dict["locationDescriptor"] = location_descriptor
        if geographic_datum is not UNSET:
            field_dict["geographicDatum"] = geographic_datum
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if rank is not UNSET:
            field_dict["rank"] = rank

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        formatted_address = d.pop("formattedAddress", UNSET)

        lot_number = d.pop("lotNumber", UNSET)

        plan_number = d.pop("planNumber", UNSET)

        road_number_1 = d.pop("roadNumber1", UNSET)

        road_number_2 = d.pop("roadNumber2", UNSET)

        road_name = d.pop("roadName", UNSET)

        road_type_code = d.pop("roadTypeCode", UNSET)

        road_suffix_code = d.pop("roadSuffixCode", UNSET)

        locality_name = d.pop("localityName", UNSET)

        postcode = d.pop("postcode", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        gnaf_id = d.pop("gnafId", UNSET)

        country = d.pop("country", UNSET)

        secondary_complex_name = d.pop("secondaryComplexName", UNSET)

        unit_type_code = d.pop("unitTypeCode", UNSET)

        unit_number = d.pop("unitNumber", UNSET)

        level_type_code = d.pop("levelTypeCode", UNSET)

        level_number = d.pop("levelNumber", UNSET)

        address_site_name = d.pop("addressSiteName", UNSET)

        complex_road_number_1 = d.pop("complexRoadNumber1", UNSET)

        complex_road_number_2 = d.pop("complexRoadNumber2", UNSET)

        complex_road_name = d.pop("complexRoadName", UNSET)

        complex_road_type_code = d.pop("complexRoadTypeCode", UNSET)

        complex_road_suffix_code = d.pop("complexRoadSuffixCode", UNSET)

        location_descriptor = d.pop("locationDescriptor", UNSET)

        geographic_datum = d.pop("geographicDatum", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        rank = d.pop("rank", UNSET)

        get_search_response_200_item = cls(
            id=id,
            href=href,
            formatted_address=formatted_address,
            lot_number=lot_number,
            plan_number=plan_number,
            road_number_1=road_number_1,
            road_number_2=road_number_2,
            road_name=road_name,
            road_type_code=road_type_code,
            road_suffix_code=road_suffix_code,
            locality_name=locality_name,
            postcode=postcode,
            state_territory_code=state_territory_code,
            gnaf_id=gnaf_id,
            country=country,
            secondary_complex_name=secondary_complex_name,
            unit_type_code=unit_type_code,
            unit_number=unit_number,
            level_type_code=level_type_code,
            level_number=level_number,
            address_site_name=address_site_name,
            complex_road_number_1=complex_road_number_1,
            complex_road_number_2=complex_road_number_2,
            complex_road_name=complex_road_name,
            complex_road_type_code=complex_road_type_code,
            complex_road_suffix_code=complex_road_suffix_code,
            location_descriptor=location_descriptor,
            geographic_datum=geographic_datum,
            latitude=latitude,
            longitude=longitude,
            rank=rank,
        )


        get_search_response_200_item.additional_properties = d
        return get_search_response_200_item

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
