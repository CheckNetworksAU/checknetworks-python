from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.address_service import AddressService
  from ..models.location_ref import LocationRef





T = TypeVar("T", bound="AddressServices")



@_attrs_define
class AddressServices:
    """ 
        Attributes:
            request_date_time (datetime.datetime | Unset): Date and time that this request was received Example:
                2021-06-07T06:48:52.474155Z.
            location (LocationRef | Unset):
            services (list[AddressService] | Unset):
     """

    request_date_time: datetime.datetime | Unset = UNSET
    location: LocationRef | Unset = UNSET
    services: list[AddressService] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.address_service import AddressService # noqa: PLC0415
        from ..models.location_ref import LocationRef # noqa: PLC0415
        request_date_time: str | Unset = UNSET
        if not isinstance(self.request_date_time, Unset):
            request_date_time = self.request_date_time.isoformat()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if request_date_time is not UNSET:
            field_dict["requestDateTime"] = request_date_time
        if location is not UNSET:
            field_dict["location"] = location
        if services is not UNSET:
            field_dict["services"] = services

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_service import AddressService # noqa: PLC0415
        from ..models.location_ref import LocationRef # noqa: PLC0415
        d = dict(src_dict)
        _request_date_time = d.pop("requestDateTime", UNSET)
        request_date_time: datetime.datetime | Unset
        if isinstance(_request_date_time,  Unset):
            request_date_time = UNSET
        else:
            request_date_time = datetime.datetime.fromisoformat(_request_date_time)




        _location = d.pop("location", UNSET)
        location: LocationRef | Unset
        if isinstance(_location,  Unset):
            location = UNSET
        else:
            location = LocationRef.from_dict(_location)




        _services = d.pop("services", UNSET)
        services: list[AddressService] | Unset = UNSET
        if _services is not UNSET:
            services = []
            for services_item_data in _services:
                services_item = AddressService.from_dict(services_item_data)



                services.append(services_item)


        address_services = cls(
            request_date_time=request_date_time,
            location=location,
            services=services,
        )


        address_services.additional_properties = d
        return address_services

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
