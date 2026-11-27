from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.portal_domain_records_item_last_check import check_portal_domain_records_item_last_check
from ..models.portal_domain_records_item_last_check import PortalDomainRecordsItemLastCheck
from ..models.portal_domain_records_item_purpose import check_portal_domain_records_item_purpose
from ..models.portal_domain_records_item_purpose import PortalDomainRecordsItemPurpose
from ..models.portal_domain_records_item_type import check_portal_domain_records_item_type
from ..models.portal_domain_records_item_type import PortalDomainRecordsItemType
from typing import cast






T = TypeVar("T", bound="PortalDomainRecordsItem")



@_attrs_define
class PortalDomainRecordsItem:
    """ 
        Attributes:
            purpose (PortalDomainRecordsItemPurpose):
            type_ (PortalDomainRecordsItemType):
            name (str):
            value (None | str):
            last_check (PortalDomainRecordsItemLastCheck): The record's result at the last verify.
     """

    purpose: PortalDomainRecordsItemPurpose
    type_: PortalDomainRecordsItemType
    name: str
    value: None | str
    last_check: PortalDomainRecordsItemLastCheck
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        purpose: str = self.purpose

        type_: str = self.type_

        name = self.name

        value: None | str
        value = self.value

        last_check: str = self.last_check


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "purpose": purpose,
            "type": type_,
            "name": name,
            "value": value,
            "lastCheck": last_check,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        purpose = check_portal_domain_records_item_purpose(d.pop("purpose"))




        type_ = check_portal_domain_records_item_type(d.pop("type"))




        name = d.pop("name")

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))


        last_check = check_portal_domain_records_item_last_check(d.pop("lastCheck"))




        portal_domain_records_item = cls(
            purpose=purpose,
            type_=type_,
            name=name,
            value=value,
            last_check=last_check,
        )


        portal_domain_records_item.additional_properties = d
        return portal_domain_records_item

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
