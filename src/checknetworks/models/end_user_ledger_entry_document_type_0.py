from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_ledger_entry_document_type_0_type import check_end_user_ledger_entry_document_type_0_type
from ..models.end_user_ledger_entry_document_type_0_type import EndUserLedgerEntryDocumentType0Type
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EndUserLedgerEntryDocumentType0")



@_attrs_define
class EndUserLedgerEntryDocumentType0:
    """ 
        Attributes:
            type_ (EndUserLedgerEntryDocumentType0Type | Unset):
            id (str | Unset):
            url (str | Unset): Its path on this API. Example: /end-users/invoices/01jd3z6r9k2m4n8p0q5s7t1v3w.
     """

    type_: EndUserLedgerEntryDocumentType0Type | Unset = UNSET
    id: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        id = self.id

        url = self.url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: EndUserLedgerEntryDocumentType0Type | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_end_user_ledger_entry_document_type_0_type(_type_)




        id = d.pop("id", UNSET)

        url = d.pop("url", UNSET)

        end_user_ledger_entry_document_type_0 = cls(
            type_=type_,
            id=id,
            url=url,
        )


        end_user_ledger_entry_document_type_0.additional_properties = d
        return end_user_ledger_entry_document_type_0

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
