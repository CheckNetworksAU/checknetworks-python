from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.release_end_user_invoice_response_202_result_action import check_release_end_user_invoice_response_202_result_action
from ..models.release_end_user_invoice_response_202_result_action import ReleaseEndUserInvoiceResponse202ResultAction
from ..models.release_end_user_invoice_response_202_result_status import check_release_end_user_invoice_response_202_result_status
from ..models.release_end_user_invoice_response_202_result_status import ReleaseEndUserInvoiceResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReleaseEndUserInvoiceResponse202Result")



@_attrs_define
class ReleaseEndUserInvoiceResponse202Result:
    """ 
        Attributes:
            id (str | Unset):
            action (ReleaseEndUserInvoiceResponse202ResultAction | Unset):
            status (ReleaseEndUserInvoiceResponse202ResultStatus | Unset):
     """

    id: str | Unset = UNSET
    action: ReleaseEndUserInvoiceResponse202ResultAction | Unset = UNSET
    status: ReleaseEndUserInvoiceResponse202ResultStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if action is not UNSET:
            field_dict["action"] = action
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _action = d.pop("action", UNSET)
        action: ReleaseEndUserInvoiceResponse202ResultAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_release_end_user_invoice_response_202_result_action(_action)




        _status = d.pop("status", UNSET)
        status: ReleaseEndUserInvoiceResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_release_end_user_invoice_response_202_result_status(_status)




        release_end_user_invoice_response_202_result = cls(
            id=id,
            action=action,
            status=status,
        )


        release_end_user_invoice_response_202_result.additional_properties = d
        return release_end_user_invoice_response_202_result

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
