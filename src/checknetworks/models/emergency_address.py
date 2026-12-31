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





T = TypeVar("T", bound="EmergencyAddress")



@_attrs_define
class EmergencyAddress:
    """ The address emergency services get for a number, with the customer it is listed under. In Australia (`country` `AU`)
    this is the number's IPND (Integrated Public Number Database) listing. Every Australian number needs one linked
    before it can be routed; the fields and their lengths are the IPND's own. In New Zealand (`country` `NZ`) it is the
    address where the service is used, which we send to New Zealand's emergency location register. Every New Zealand
    landline or mobile number needs one before it goes into service; an 0800 or 0508 number takes none. A number takes
    an address in its own country only. Link a number to an address with `emergencyAddressId` on `PATCH
    /numbers/{number}`.

        Attributes:
            id (UUID | Unset): The address's identifier, as `emergencyAddressId` on a number names it. Example:
                9b2f4c1e-6a7d-4e0b-9c3a-2d5e8f1a7b64.
            country (EmergencyAddressCountry | Unset): The country whose emergency register lists the address. Leave it out
                for `AU`. It cannot change: an edit that sends another country answers `422` on this field. On an `NZ` address,
                `listing` and `directoryAddress` are ours to fill (unlisted, business), and the Australian-only service address
                fields (`gnafPid`, `building*`, `floor*`, `streetType`, `streetSuffix` and `state`) are null. Default: 'AU'.
                Example: AU.
            label (str | Unset): Your name for the address. Unique on your account. Example: Head Office.
            listing (EmergencyAddressListing | Unset):
            customer (EmergencyAddressCustomer | Unset):
            service_address (EmergencyAddressServiceAddress | Unset): Where the service is used. This is the address
                emergency services are sent to. On an `AU` address, give a `streetName` or a `buildingProperty`. On an `NZ`
                address, give `houseNumber`, `streetName`, `locality` (the town or city), `postcode` and `usage`; a PO Box or
                private bag answers `422`.
            directory_address (EmergencyAddressDirectoryAddress | Unset): The address printed in directories. On an `LE` or
                `SA` listing that does not use the service address, `locality`, `state`, `postcode` and a `streetName` or
                `buildingProperty` are required.
            live_numbers (int | Unset): How many of your numbers are listed at this address. It cannot be deleted while any
                are. Example: 2.
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    id: UUID | Unset = UNSET
    country: EmergencyAddressCountry | Unset = 'AU'
    label: str | Unset = UNSET
    listing: EmergencyAddressListing | Unset = UNSET
    customer: EmergencyAddressCustomer | Unset = UNSET
    service_address: EmergencyAddressServiceAddress | Unset = UNSET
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
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country


        label = self.label

        listing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.listing, Unset):
            listing = self.listing.to_dict()

        customer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.customer, Unset):
            customer = self.customer.to_dict()

        service_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_address, Unset):
            service_address = self.service_address.to_dict()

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
        })
        if id is not UNSET:
            field_dict["id"] = id
        if country is not UNSET:
            field_dict["country"] = country
        if label is not UNSET:
            field_dict["label"] = label
        if listing is not UNSET:
            field_dict["listing"] = listing
        if customer is not UNSET:
            field_dict["customer"] = customer
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address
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




        label = d.pop("label", UNSET)

        _listing = d.pop("listing", UNSET)
        listing: EmergencyAddressListing | Unset
        if isinstance(_listing,  Unset):
            listing = UNSET
        else:
            listing = EmergencyAddressListing.from_dict(_listing)




        _customer = d.pop("customer", UNSET)
        customer: EmergencyAddressCustomer | Unset
        if isinstance(_customer,  Unset):
            customer = UNSET
        else:
            customer = EmergencyAddressCustomer.from_dict(_customer)




        _service_address = d.pop("serviceAddress", UNSET)
        service_address: EmergencyAddressServiceAddress | Unset
        if isinstance(_service_address,  Unset):
            service_address = UNSET
        else:
            service_address = EmergencyAddressServiceAddress.from_dict(_service_address)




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


        emergency_address = cls(
            id=id,
            country=country,
            label=label,
            listing=listing,
            customer=customer,
            service_address=service_address,
            directory_address=directory_address,
            live_numbers=live_numbers,
            created_at=created_at,
            updated_at=updated_at,
        )


        emergency_address.additional_properties = d
        return emergency_address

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
