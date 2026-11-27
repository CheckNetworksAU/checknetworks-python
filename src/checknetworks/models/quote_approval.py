from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="QuoteApproval")



@_attrs_define
class QuoteApproval:
    """ 
        Attributes:
            approval_required (bool | Unset): Whether RPS Approval is required for this quote to progress.
            approval_given (bool | Unset): Whether RPS Approval has been received by nbn for this quote.
            approval_timestamp (datetime.datetime | Unset): When the RSP Approval was given for this quote.
     """

    approval_required: bool | Unset = UNSET
    approval_given: bool | Unset = UNSET
    approval_timestamp: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        approval_required = self.approval_required

        approval_given = self.approval_given

        approval_timestamp: str | Unset = UNSET
        if not isinstance(self.approval_timestamp, Unset):
            approval_timestamp = self.approval_timestamp.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if approval_required is not UNSET:
            field_dict["approvalRequired"] = approval_required
        if approval_given is not UNSET:
            field_dict["approvalGiven"] = approval_given
        if approval_timestamp is not UNSET:
            field_dict["approvalTimestamp"] = approval_timestamp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_required = d.pop("approvalRequired", UNSET)

        approval_given = d.pop("approvalGiven", UNSET)

        _approval_timestamp = d.pop("approvalTimestamp", UNSET)
        approval_timestamp: datetime.datetime | Unset
        if isinstance(_approval_timestamp,  Unset):
            approval_timestamp = UNSET
        else:
            approval_timestamp = datetime.datetime.fromisoformat(_approval_timestamp)




        quote_approval = cls(
            approval_required=approval_required,
            approval_given=approval_given,
            approval_timestamp=approval_timestamp,
        )


        quote_approval.additional_properties = d
        return quote_approval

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
