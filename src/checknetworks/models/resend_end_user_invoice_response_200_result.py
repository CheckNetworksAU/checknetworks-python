from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.resend_end_user_invoice_response_200_result_status import check_resend_end_user_invoice_response_200_result_status
from ..models.resend_end_user_invoice_response_200_result_status import ResendEndUserInvoiceResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ResendEndUserInvoiceResponse200Result")



@_attrs_define
class ResendEndUserInvoiceResponse200Result:
    """ 
        Attributes:
            id (str | Unset):
            status (ResendEndUserInvoiceResponse200ResultStatus | Unset):
     """

    id: str | Unset = UNSET
    status: ResendEndUserInvoiceResponse200ResultStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _status = d.pop("status", UNSET)
        status: ResendEndUserInvoiceResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_resend_end_user_invoice_response_200_result_status(_status)




        resend_end_user_invoice_response_200_result = cls(
            id=id,
            status=status,
        )


        resend_end_user_invoice_response_200_result.additional_properties = d
        return resend_end_user_invoice_response_200_result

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
