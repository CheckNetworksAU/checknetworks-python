from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_end_user_ledger_adjustment_response_201_result_document_type import check_post_end_user_ledger_adjustment_response_201_result_document_type
from ..models.post_end_user_ledger_adjustment_response_201_result_document_type import PostEndUserLedgerAdjustmentResponse201ResultDocumentType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostEndUserLedgerAdjustmentResponse201ResultDocument")



@_attrs_define
class PostEndUserLedgerAdjustmentResponse201ResultDocument:
    """ The invoice or credit note the adjustment issued.

        Attributes:
            type_ (PostEndUserLedgerAdjustmentResponse201ResultDocumentType | Unset):
            id (str | Unset): Its id, as `GET /end-users/invoices/{id}` or the end user's credit notes name it.
            number (str | Unset):
            total (str | Unset): Its total, inc. GST.
     """

    type_: PostEndUserLedgerAdjustmentResponse201ResultDocumentType | Unset = UNSET
    id: str | Unset = UNSET
    number: str | Unset = UNSET
    total: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        id = self.id

        number = self.number

        total = self.total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if number is not UNSET:
            field_dict["number"] = number
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: PostEndUserLedgerAdjustmentResponse201ResultDocumentType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_post_end_user_ledger_adjustment_response_201_result_document_type(_type_)




        id = d.pop("id", UNSET)

        number = d.pop("number", UNSET)

        total = d.pop("total", UNSET)

        post_end_user_ledger_adjustment_response_201_result_document = cls(
            type_=type_,
            id=id,
            number=number,
            total=total,
        )


        post_end_user_ledger_adjustment_response_201_result_document.additional_properties = d
        return post_end_user_ledger_adjustment_response_201_result_document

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
