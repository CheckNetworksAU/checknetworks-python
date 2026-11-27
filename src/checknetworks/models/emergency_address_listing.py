from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.emergency_address_listing_list_code import check_emergency_address_listing_list_code
from ..models.emergency_address_listing_list_code import EmergencyAddressListingListCode
from ..models.emergency_address_listing_usage_code import check_emergency_address_listing_usage_code
from ..models.emergency_address_listing_usage_code import EmergencyAddressListingUsageCode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmergencyAddressListing")



@_attrs_define
class EmergencyAddressListing:
    """ 
        Attributes:
            list_code (EmergencyAddressListingListCode | Unset): How the listing appears in directories. `LE` is a listed
                entry. `UL` is unlisted. `SA` is listed with the address suppressed.
            usage_code (EmergencyAddressListingUsageCode | Unset): Who uses the service. `R` is residential. `B` is
                business. `G` is government. `C` is charity. `N` is not available.
            finding_name_same_as_customer (bool | Unset): Whether the directory finding name is the customer's name. When
                false on an `LE` or `SA` listing, `findingName1` is required. Default: True.
            finding_name_1 (None | str | Unset):
            finding_name_2 (None | str | Unset):
            finding_title (None | str | Unset):
     """

    list_code: EmergencyAddressListingListCode | Unset = UNSET
    usage_code: EmergencyAddressListingUsageCode | Unset = UNSET
    finding_name_same_as_customer: bool | Unset = True
    finding_name_1: None | str | Unset = UNSET
    finding_name_2: None | str | Unset = UNSET
    finding_title: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        list_code: str | Unset = UNSET
        if not isinstance(self.list_code, Unset):
            list_code = self.list_code


        usage_code: str | Unset = UNSET
        if not isinstance(self.usage_code, Unset):
            usage_code = self.usage_code


        finding_name_same_as_customer = self.finding_name_same_as_customer

        finding_name_1: None | str | Unset
        if isinstance(self.finding_name_1, Unset):
            finding_name_1 = UNSET
        else:
            finding_name_1 = self.finding_name_1

        finding_name_2: None | str | Unset
        if isinstance(self.finding_name_2, Unset):
            finding_name_2 = UNSET
        else:
            finding_name_2 = self.finding_name_2

        finding_title: None | str | Unset
        if isinstance(self.finding_title, Unset):
            finding_title = UNSET
        else:
            finding_title = self.finding_title


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if list_code is not UNSET:
            field_dict["listCode"] = list_code
        if usage_code is not UNSET:
            field_dict["usageCode"] = usage_code
        if finding_name_same_as_customer is not UNSET:
            field_dict["findingNameSameAsCustomer"] = finding_name_same_as_customer
        if finding_name_1 is not UNSET:
            field_dict["findingName1"] = finding_name_1
        if finding_name_2 is not UNSET:
            field_dict["findingName2"] = finding_name_2
        if finding_title is not UNSET:
            field_dict["findingTitle"] = finding_title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _list_code = d.pop("listCode", UNSET)
        list_code: EmergencyAddressListingListCode | Unset
        if isinstance(_list_code,  Unset):
            list_code = UNSET
        else:
            list_code = check_emergency_address_listing_list_code(_list_code)




        _usage_code = d.pop("usageCode", UNSET)
        usage_code: EmergencyAddressListingUsageCode | Unset
        if isinstance(_usage_code,  Unset):
            usage_code = UNSET
        else:
            usage_code = check_emergency_address_listing_usage_code(_usage_code)




        finding_name_same_as_customer = d.pop("findingNameSameAsCustomer", UNSET)

        def _parse_finding_name_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding_name_1 = _parse_finding_name_1(d.pop("findingName1", UNSET))


        def _parse_finding_name_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding_name_2 = _parse_finding_name_2(d.pop("findingName2", UNSET))


        def _parse_finding_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding_title = _parse_finding_title(d.pop("findingTitle", UNSET))


        emergency_address_listing = cls(
            list_code=list_code,
            usage_code=usage_code,
            finding_name_same_as_customer=finding_name_same_as_customer,
            finding_name_1=finding_name_1,
            finding_name_2=finding_name_2,
            finding_title=finding_title,
        )


        emergency_address_listing.additional_properties = d
        return emergency_address_listing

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
