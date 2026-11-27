from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.did_number_ipnd_type_0_directory_listing_type_1 import check_did_number_ipnd_type_0_directory_listing_type_1
from ..models.did_number_ipnd_type_0_directory_listing_type_1 import DidNumberIpndType0DirectoryListingType1
from ..models.did_number_ipnd_type_0_directory_listing_type_2_type_1 import check_did_number_ipnd_type_0_directory_listing_type_2_type_1
from ..models.did_number_ipnd_type_0_directory_listing_type_2_type_1 import DidNumberIpndType0DirectoryListingType2Type1
from ..models.did_number_ipnd_type_0_directory_listing_type_3_type_1 import check_did_number_ipnd_type_0_directory_listing_type_3_type_1
from ..models.did_number_ipnd_type_0_directory_listing_type_3_type_1 import DidNumberIpndType0DirectoryListingType3Type1
from ..models.did_number_ipnd_type_0_status import check_did_number_ipnd_type_0_status
from ..models.did_number_ipnd_type_0_status import DidNumberIpndType0Status
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.did_number_ipnd_type_0_errors_item import DidNumberIpndType0ErrorsItem





T = TypeVar("T", bound="DidNumberIpndType0")



@_attrs_define
class DidNumberIpndType0:
    """ The last IPND record we sent for this number and what the IPND said about it. Null when we have sent none. The IPND
    record is the number's address. We upload it to the national database after the fact. It never changes how a call is
    routed or connected, and a call to 000 goes through whatever it says. A rejected record needs the emergency address
    fixed, so emergency services get the right one.

        Attributes:
            status (DidNumberIpndType0Status): `waiting` until the IPND answers. `accepted` means the IPND took the record.
                `rejected` means it refused the record, and `errors` has the reasons. `fileRejected` means it refused the whole
                upload the record was in, so the record itself is not at fault.
            last_submitted_at (datetime.datetime | None): When we uploaded the record. Null while it waits to go.
            directory_listing (DidNumberIpndType0DirectoryListingType1 | DidNumberIpndType0DirectoryListingType2Type1 |
                DidNumberIpndType0DirectoryListingType3Type1 | None): Whether the record lists the number in the public
                directory, as the emergency address's list code sets it. `unlisted` means it is not listed. `serviceAddress`
                means it is listed at the service address. `separateAddress` means it is listed at a separate directory address.
                Null when the address is no longer on the account.
            errors (list[DidNumberIpndType0ErrorsItem]): Each code the IPND returned, explained. Empty when there were none.
     """

    status: DidNumberIpndType0Status
    last_submitted_at: datetime.datetime | None
    directory_listing: DidNumberIpndType0DirectoryListingType1 | DidNumberIpndType0DirectoryListingType2Type1 | DidNumberIpndType0DirectoryListingType3Type1 | None
    errors: list[DidNumberIpndType0ErrorsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.did_number_ipnd_type_0_errors_item import DidNumberIpndType0ErrorsItem # noqa: PLC0415
        status: str = self.status

        last_submitted_at: None | str
        if isinstance(self.last_submitted_at, datetime.datetime):
            last_submitted_at = self.last_submitted_at.isoformat()
        else:
            last_submitted_at = self.last_submitted_at

        directory_listing: None | str
        if isinstance(self.directory_listing, str):
            directory_listing = self.directory_listing
        elif isinstance(self.directory_listing, str):
            directory_listing = self.directory_listing
        elif isinstance(self.directory_listing, str):
            directory_listing = self.directory_listing
        else:
            directory_listing = self.directory_listing

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "lastSubmittedAt": last_submitted_at,
            "directoryListing": directory_listing,
            "errors": errors,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.did_number_ipnd_type_0_errors_item import DidNumberIpndType0ErrorsItem # noqa: PLC0415
        d = dict(src_dict)
        status = check_did_number_ipnd_type_0_status(d.pop("status"))




        def _parse_last_submitted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_submitted_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_submitted_at = _parse_last_submitted_at(d.pop("lastSubmittedAt"))


        def _parse_directory_listing(data: object) -> DidNumberIpndType0DirectoryListingType1 | DidNumberIpndType0DirectoryListingType2Type1 | DidNumberIpndType0DirectoryListingType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                directory_listing_type_1 = check_did_number_ipnd_type_0_directory_listing_type_1(data)



                return directory_listing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                directory_listing_type_2_type_1 = check_did_number_ipnd_type_0_directory_listing_type_2_type_1(data)



                return directory_listing_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                directory_listing_type_3_type_1 = check_did_number_ipnd_type_0_directory_listing_type_3_type_1(data)



                return directory_listing_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DidNumberIpndType0DirectoryListingType1 | DidNumberIpndType0DirectoryListingType2Type1 | DidNumberIpndType0DirectoryListingType3Type1 | None, data)

        directory_listing = _parse_directory_listing(d.pop("directoryListing"))


        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = DidNumberIpndType0ErrorsItem.from_dict(errors_item_data)



            errors.append(errors_item)


        did_number_ipnd_type_0 = cls(
            status=status,
            last_submitted_at=last_submitted_at,
            directory_listing=directory_listing,
            errors=errors,
        )


        did_number_ipnd_type_0.additional_properties = d
        return did_number_ipnd_type_0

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
