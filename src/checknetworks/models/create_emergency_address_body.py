from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.emergency_address_country import check_emergency_address_country
from ..models.emergency_address_country import EmergencyAddressCountry
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.emergency_address_customer import EmergencyAddressCustomer
  from ..models.emergency_address_directory_address import EmergencyAddressDirectoryAddress
  from ..models.emergency_address_listing import EmergencyAddressListing
  from ..models.emergency_address_service_address import EmergencyAddressServiceAddress





T = TypeVar("T", bound="CreateEmergencyAddressBody")



@_attrs_define
class CreateEmergencyAddressBody:
    """ 
        Attributes:
            label (str): Your name for the address. Unique on your account. Example: Head Office.
            listing (EmergencyAddressListing):
            customer (EmergencyAddressCustomer):
            service_address (EmergencyAddressServiceAddress): Where the service is used. This is the address emergency
                services are sent to. Give a `streetName` or a `buildingProperty`.
            id (UUID | Unset): The address's identifier, as `emergencyAddressId` on a number names it. Example:
                9b2f4c1e-6a7d-4e0b-9c3a-2d5e8f1a7b64.
            country (EmergencyAddressCountry | Unset): The country whose emergency register lists the address. `AU` is the
                only value today. You can leave it out when you create an address. Example: AU.
            directory_address (EmergencyAddressDirectoryAddress | Unset): The address printed in directories. On an `LE` or
                `SA` listing that does not use the service address, `locality`, `state`, `postcode` and a `streetName` or
                `buildingProperty` are required.
            live_numbers (int | Unset): How many of your numbers are listed at this address. It cannot be deleted while any
                are. Example: 2.
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    label: str
    listing: EmergencyAddressListing
    customer: EmergencyAddressCustomer
    service_address: EmergencyAddressServiceAddress
    id: UUID | Unset = UNSET
    country: EmergencyAddressCountry | Unset = UNSET
    directory_address: EmergencyAddressDirectoryAddress | Unset = UNSET
    live_numbers: int | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.emergency_address_customer import EmergencyAddressCustomer # noqa: PLC0415
        from ..models.emergency_address_directory_address import EmergencyAddressDirectoryAddress # noqa: PLC0415
        from ..models.emergency_address_listing import EmergencyAddressListing # noqa: PLC0415
        from ..models.emergency_address_service_address import EmergencyAddressServiceAddress # noqa: PLC0415
        label = self.label

        listing = self.listing.to_dict()

        customer = self.customer.to_dict()

        service_address = self.service_address.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country


        directory_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.directory_address, Unset):
            directory_address = self.directory_address.to_dict()

        live_numbers = self.live_numbers

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "label": label,
            "listing": listing,
            "customer": customer,
            "serviceAddress": service_address,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if country is not UNSET:
            field_dict["country"] = country
        if directory_address is not UNSET:
            field_dict["directoryAddress"] = directory_address
        if live_numbers is not UNSET:
            field_dict["liveNumbers"] = live_numbers
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.emergency_address_customer import EmergencyAddressCustomer # noqa: PLC0415
        from ..models.emergency_address_directory_address import EmergencyAddressDirectoryAddress # noqa: PLC0415
        from ..models.emergency_address_listing import EmergencyAddressListing # noqa: PLC0415
        from ..models.emergency_address_service_address import EmergencyAddressServiceAddress # noqa: PLC0415
        d = dict(src_dict)
        label = d.pop("label")

        listing = EmergencyAddressListing.from_dict(d.pop("listing"))




        customer = EmergencyAddressCustomer.from_dict(d.pop("customer"))




        service_address = EmergencyAddressServiceAddress.from_dict(d.pop("serviceAddress"))




        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _country = d.pop("country", UNSET)
        country: EmergencyAddressCountry | Unset
        if isinstance(_country,  Unset):
            country = UNSET
        else:
            country = check_emergency_address_country(_country)




        _directory_address = d.pop("directoryAddress", UNSET)
        directory_address: EmergencyAddressDirectoryAddress | Unset
        if isinstance(_directory_address,  Unset):
            directory_address = UNSET
        else:
            directory_address = EmergencyAddressDirectoryAddress.from_dict(_directory_address)




        live_numbers = d.pop("liveNumbers", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        create_emergency_address_body = cls(
            label=label,
            listing=listing,
            customer=customer,
            service_address=service_address,
            id=id,
            country=country,
            directory_address=directory_address,
            live_numbers=live_numbers,
            created_at=created_at,
            updated_at=updated_at,
        )


        create_emergency_address_body.additional_properties = d
        return create_emergency_address_body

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
