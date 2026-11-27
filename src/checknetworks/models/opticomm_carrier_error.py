from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommCarrierError")



@_attrs_define
class OpticommCarrierError:
    """ Opticomm's own error object, relayed verbatim when the carrier rejected the request — the same shape their API
    documents, so an integration built against Opticomm reads it unchanged. Errors that originate with Check Networks
    (authentication, scopes, validation, ownership) use the standard `Error` envelope instead.

        Attributes:
            code (float | Unset): The carrier's application error code.
            reason (str | Unset): Explanation of the reason for the error.
            message (str | Unset): Detail and corrective actions, suitable for display.
            status (str | Unset): HTTP status code extension.
            reference_error (str | Unset):
            type_ (str | Unset): Subclass of the exception, e.g. InvalidAddressException.
     """

    code: float | Unset = UNSET
    reason: str | Unset = UNSET
    message: str | Unset = UNSET
    status: str | Unset = UNSET
    reference_error: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        reason = self.reason

        message = self.message

        status = self.status

        reference_error = self.reference_error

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
        if reference_error is not UNSET:
            field_dict["referenceError"] = reference_error
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        reason = d.pop("reason", UNSET)

        message = d.pop("message", UNSET)

        status = d.pop("status", UNSET)

        reference_error = d.pop("referenceError", UNSET)

        type_ = d.pop("type", UNSET)

        opticomm_carrier_error = cls(
            code=code,
            reason=reason,
            message=message,
            status=status,
            reference_error=reference_error,
            type_=type_,
        )


        opticomm_carrier_error.additional_properties = d
        return opticomm_carrier_error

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
