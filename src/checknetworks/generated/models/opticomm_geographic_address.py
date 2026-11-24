from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OpticommGeographicAddress")



@_attrs_define
class OpticommGeographicAddress:
    """ An Opticomm property, in the carrier's own npis-address `geographicAddress` shape — an integration built against
    Opticomm reads it unchanged. Served from Check Networks' daily-imported property dataset. Fields the feed does not
    carry for a property are omitted, never null; `href` points at this API's own resource.

        Attributes:
            id (str | Unset): The Opticomm Property ID (OPC #). Example: OPC000000018908.
            href (str | Unset): This property's address on this API. Example:
                https://api.checknetworks.com/opticomm/geographicAddress/OPC000000018908.
            name (str | Unset): The full display address. Example: 4 Tiarella Street, Point Cook, VIC 3030.
            serviceability_class (int | Unset): The property's serviceability class, as the carrier's own responses carry it
                (a number, e.g. 3 = serviceable FTTP). Example: 3.
            unit_type_code (str | Unset):  Example: Unit.
            unit_number (str | Unset):  Example: 2.
            lot_number (str | Unset):  Example: 316.
            road_number_1 (str | Unset):  Example: 4.
            road_number_2 (str | Unset):
            road_name (str | Unset):  Example: Tiarella.
            road_type_code (str | Unset):  Example: Street.
            postcode (str | Unset):  Example: 3030.
            locality_name (str | Unset):  Example: Point Cook.
            state_territory_code (str | Unset):  Example: VIC.
            country (str | Unset):  Example: Australia.
            community (str | Unset): The Opticomm community (estate) name. Example: Alamanda.
            community_code (str | Unset):  Example: ALMN.
            exchange (str | Unset):  Example: ALMN.
            osa_id (str | Unset): The Opticomm serving area id. Example: OSA400000000001.
            rfs_date (datetime.date | Unset): Ready-for-service date. Example: 2009-02-28.
            olc_date (datetime.date | Unset):
            transition_start (datetime.date | Unset):
            transition_end (datetime.date | Unset):
            gnaf (str | Unset): The property's G-NAF address PID, when the carrier has matched one — a public identifier,
                kept as upstream sends it. Example: GAVIC421715561.
            latitude (str | Unset):  Example: -37.90280666.
            longitude (str | Unset):  Example: 144.74954667.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    name: str | Unset = UNSET
    serviceability_class: int | Unset = UNSET
    unit_type_code: str | Unset = UNSET
    unit_number: str | Unset = UNSET
    lot_number: str | Unset = UNSET
    road_number_1: str | Unset = UNSET
    road_number_2: str | Unset = UNSET
    road_name: str | Unset = UNSET
    road_type_code: str | Unset = UNSET
    postcode: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    country: str | Unset = UNSET
    community: str | Unset = UNSET
    community_code: str | Unset = UNSET
    exchange: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    rfs_date: datetime.date | Unset = UNSET
    olc_date: datetime.date | Unset = UNSET
    transition_start: datetime.date | Unset = UNSET
    transition_end: datetime.date | Unset = UNSET
    gnaf: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        name = self.name

        serviceability_class = self.serviceability_class

        unit_type_code = self.unit_type_code

        unit_number = self.unit_number

        lot_number = self.lot_number

        road_number_1 = self.road_number_1

        road_number_2 = self.road_number_2

        road_name = self.road_name

        road_type_code = self.road_type_code

        postcode = self.postcode

        locality_name = self.locality_name

        state_territory_code = self.state_territory_code

        country = self.country

        community = self.community

        community_code = self.community_code

        exchange = self.exchange

        osa_id = self.osa_id

        rfs_date: str | Unset = UNSET
        if not isinstance(self.rfs_date, Unset):
            rfs_date = self.rfs_date.isoformat()

        olc_date: str | Unset = UNSET
        if not isinstance(self.olc_date, Unset):
            olc_date = self.olc_date.isoformat()

        transition_start: str | Unset = UNSET
        if not isinstance(self.transition_start, Unset):
            transition_start = self.transition_start.isoformat()

        transition_end: str | Unset = UNSET
        if not isinstance(self.transition_end, Unset):
            transition_end = self.transition_end.isoformat()

        gnaf = self.gnaf

        latitude = self.latitude

        longitude = self.longitude


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if name is not UNSET:
            field_dict["name"] = name
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if unit_type_code is not UNSET:
            field_dict["unitTypeCode"] = unit_type_code
        if unit_number is not UNSET:
            field_dict["unitNumber"] = unit_number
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
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name
        if state_territory_code is not UNSET:
            field_dict["stateTerritoryCode"] = state_territory_code
        if country is not UNSET:
            field_dict["country"] = country
        if community is not UNSET:
            field_dict["community"] = community
        if community_code is not UNSET:
            field_dict["communityCode"] = community_code
        if exchange is not UNSET:
            field_dict["exchange"] = exchange
        if osa_id is not UNSET:
            field_dict["osaId"] = osa_id
        if rfs_date is not UNSET:
            field_dict["rfsDate"] = rfs_date
        if olc_date is not UNSET:
            field_dict["olcDate"] = olc_date
        if transition_start is not UNSET:
            field_dict["transitionStart"] = transition_start
        if transition_end is not UNSET:
            field_dict["transitionEnd"] = transition_end
        if gnaf is not UNSET:
            field_dict["GNAF"] = gnaf
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        name = d.pop("name", UNSET)

        serviceability_class = d.pop("serviceabilityClass", UNSET)

        unit_type_code = d.pop("unitTypeCode", UNSET)

        unit_number = d.pop("unitNumber", UNSET)

        lot_number = d.pop("lotNumber", UNSET)

        road_number_1 = d.pop("roadNumber1", UNSET)

        road_number_2 = d.pop("roadNumber2", UNSET)

        road_name = d.pop("roadName", UNSET)

        road_type_code = d.pop("roadTypeCode", UNSET)

        postcode = d.pop("postcode", UNSET)

        locality_name = d.pop("localityName", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        country = d.pop("country", UNSET)

        community = d.pop("community", UNSET)

        community_code = d.pop("communityCode", UNSET)

        exchange = d.pop("exchange", UNSET)

        osa_id = d.pop("osaId", UNSET)

        _rfs_date = d.pop("rfsDate", UNSET)
        rfs_date: datetime.date | Unset
        if isinstance(_rfs_date,  Unset):
            rfs_date = UNSET
        else:
            rfs_date = datetime.date.fromisoformat(_rfs_date)




        _olc_date = d.pop("olcDate", UNSET)
        olc_date: datetime.date | Unset
        if isinstance(_olc_date,  Unset):
            olc_date = UNSET
        else:
            olc_date = datetime.date.fromisoformat(_olc_date)




        _transition_start = d.pop("transitionStart", UNSET)
        transition_start: datetime.date | Unset
        if isinstance(_transition_start,  Unset):
            transition_start = UNSET
        else:
            transition_start = datetime.date.fromisoformat(_transition_start)




        _transition_end = d.pop("transitionEnd", UNSET)
        transition_end: datetime.date | Unset
        if isinstance(_transition_end,  Unset):
            transition_end = UNSET
        else:
            transition_end = datetime.date.fromisoformat(_transition_end)




        gnaf = d.pop("GNAF", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        opticomm_geographic_address = cls(
            id=id,
            href=href,
            name=name,
            serviceability_class=serviceability_class,
            unit_type_code=unit_type_code,
            unit_number=unit_number,
            lot_number=lot_number,
            road_number_1=road_number_1,
            road_number_2=road_number_2,
            road_name=road_name,
            road_type_code=road_type_code,
            postcode=postcode,
            locality_name=locality_name,
            state_territory_code=state_territory_code,
            country=country,
            community=community,
            community_code=community_code,
            exchange=exchange,
            osa_id=osa_id,
            rfs_date=rfs_date,
            olc_date=olc_date,
            transition_start=transition_start,
            transition_end=transition_end,
            gnaf=gnaf,
            latitude=latitude,
            longitude=longitude,
        )


        opticomm_geographic_address.additional_properties = d
        return opticomm_geographic_address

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
