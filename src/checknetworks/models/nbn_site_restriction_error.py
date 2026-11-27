from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="NbnSiteRestrictionError")



@_attrs_define
class NbnSiteRestrictionError:
    """ nbn's refusal of a qualification item, as nbn sends it. On a Service Transfer check, the reason the `serviceRef` did
    not validate:

     - RJ002003 - The provided AVC does not exist: {AVC}
     - RJ002004 - The provided AVC has recently been disconnected: {AVC}
     - RJ002005 - The provided AVC exists at a different location: {AVC}
     - RJ002006 - The provided AVC has recently been disconnected at a different location: {AVC}

        Attributes:
            code (str | Unset): nbn's error code. Example: RJ002003.
            reason (str | Unset): nbn's explanation. Example: The provided AVC does not exist: AVC000000000001.
            message (str | Unset): Further detail, when nbn gives it.
            status (str | Unset): The status nbn reports with the error, when it gives one.
            type_ (str | Unset): nbn's error type, when it gives one.
     """

    code: str | Unset = UNSET
    reason: str | Unset = UNSET
    message: str | Unset = UNSET
    status: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        reason = self.reason

        message = self.message

        status = self.status

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        reason = d.pop("reason", UNSET)

        message = d.pop("message", UNSET)

        status = d.pop("status", UNSET)

        type_ = d.pop("@type", UNSET)

        nbn_site_restriction_error = cls(
            code=code,
            reason=reason,
            message=message,
            status=status,
            type_=type_,
        )


        nbn_site_restriction_error.additional_properties = d
        return nbn_site_restriction_error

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
