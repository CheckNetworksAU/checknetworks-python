from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.fibre_uplift_address import FibreUpliftAddress
  from ..models.fibre_uplift_sq import FibreUpliftSQ
  from ..models.technology_change import TechnologyChange





T = TypeVar("T", bound="FibreUpliftLocations")



@_attrs_define
class FibreUpliftLocations:
    """ 
        Attributes:
            location_ref (str | Unset): NBN Location reference
            address (FibreUpliftAddress | Unset):
            service_qualification (FibreUpliftSQ | Unset):
            technology_change (TechnologyChange | Unset):
            listing_type (None | str | Unset): Listing Type
     """

    location_ref: str | Unset = UNSET
    address: FibreUpliftAddress | Unset = UNSET
    service_qualification: FibreUpliftSQ | Unset = UNSET
    technology_change: TechnologyChange | Unset = UNSET
    listing_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fibre_uplift_address import FibreUpliftAddress # noqa: PLC0415
        from ..models.fibre_uplift_sq import FibreUpliftSQ # noqa: PLC0415
        from ..models.technology_change import TechnologyChange # noqa: PLC0415
        location_ref = self.location_ref

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        service_qualification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_qualification, Unset):
            service_qualification = self.service_qualification.to_dict()

        technology_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.technology_change, Unset):
            technology_change = self.technology_change.to_dict()

        listing_type: None | str | Unset
        if isinstance(self.listing_type, Unset):
            listing_type = UNSET
        else:
            listing_type = self.listing_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if location_ref is not UNSET:
            field_dict["locationRef"] = location_ref
        if address is not UNSET:
            field_dict["address"] = address
        if service_qualification is not UNSET:
            field_dict["serviceQualification"] = service_qualification
        if technology_change is not UNSET:
            field_dict["technologyChange"] = technology_change
        if listing_type is not UNSET:
            field_dict["listingType"] = listing_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fibre_uplift_address import FibreUpliftAddress # noqa: PLC0415
        from ..models.fibre_uplift_sq import FibreUpliftSQ # noqa: PLC0415
        from ..models.technology_change import TechnologyChange # noqa: PLC0415
        d = dict(src_dict)
        location_ref = d.pop("locationRef", UNSET)

        _address = d.pop("address", UNSET)
        address: FibreUpliftAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = FibreUpliftAddress.from_dict(_address)




        _service_qualification = d.pop("serviceQualification", UNSET)
        service_qualification: FibreUpliftSQ | Unset
        if isinstance(_service_qualification,  Unset):
            service_qualification = UNSET
        else:
            service_qualification = FibreUpliftSQ.from_dict(_service_qualification)




        _technology_change = d.pop("technologyChange", UNSET)
        technology_change: TechnologyChange | Unset
        if isinstance(_technology_change,  Unset):
            technology_change = UNSET
        else:
            technology_change = TechnologyChange.from_dict(_technology_change)




        def _parse_listing_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_type = _parse_listing_type(d.pop("listingType", UNSET))


        fibre_uplift_locations = cls(
            location_ref=location_ref,
            address=address,
            service_qualification=service_qualification,
            technology_change=technology_change,
            listing_type=listing_type,
        )


        fibre_uplift_locations.additional_properties = d
        return fibre_uplift_locations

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
