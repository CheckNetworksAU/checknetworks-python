from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_end_user_ledger_adjustment_response_200_result_document import PostEndUserLedgerAdjustmentResponse200ResultDocument
  from ..models.post_end_user_ledger_adjustment_response_200_result_entry_type_0 import PostEndUserLedgerAdjustmentResponse200ResultEntryType0





T = TypeVar("T", bound="PostEndUserLedgerAdjustmentResponse200Result")



@_attrs_define
class PostEndUserLedgerAdjustmentResponse200Result:
    """ 
        Attributes:
            document (PostEndUserLedgerAdjustmentResponse200ResultDocument | Unset): The invoice or credit note the
                adjustment issued.
            entry (None | PostEndUserLedgerAdjustmentResponse200ResultEntryType0 | Unset): The document's entry on the end
                user's ledger. Null while we hold the invoice.
            currency (str | Unset):
            balance (str | Unset): What the end user owes now.
     """

    document: PostEndUserLedgerAdjustmentResponse200ResultDocument | Unset = UNSET
    entry: None | PostEndUserLedgerAdjustmentResponse200ResultEntryType0 | Unset = UNSET
    currency: str | Unset = UNSET
    balance: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_end_user_ledger_adjustment_response_200_result_document import PostEndUserLedgerAdjustmentResponse200ResultDocument # noqa: PLC0415
        from ..models.post_end_user_ledger_adjustment_response_200_result_entry_type_0 import PostEndUserLedgerAdjustmentResponse200ResultEntryType0 # noqa: PLC0415
        document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        entry: dict[str, Any] | None | Unset
        if isinstance(self.entry, Unset):
            entry = UNSET
        elif isinstance(self.entry, PostEndUserLedgerAdjustmentResponse200ResultEntryType0):
            entry = self.entry.to_dict()
        else:
            entry = self.entry

        currency = self.currency

        balance = self.balance


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if document is not UNSET:
            field_dict["document"] = document
        if entry is not UNSET:
            field_dict["entry"] = entry
        if currency is not UNSET:
            field_dict["currency"] = currency
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_end_user_ledger_adjustment_response_200_result_document import PostEndUserLedgerAdjustmentResponse200ResultDocument # noqa: PLC0415
        from ..models.post_end_user_ledger_adjustment_response_200_result_entry_type_0 import PostEndUserLedgerAdjustmentResponse200ResultEntryType0 # noqa: PLC0415
        d = dict(src_dict)
        _document = d.pop("document", UNSET)
        document: PostEndUserLedgerAdjustmentResponse200ResultDocument | Unset
        if isinstance(_document,  Unset):
            document = UNSET
        else:
            document = PostEndUserLedgerAdjustmentResponse200ResultDocument.from_dict(_document)




        def _parse_entry(data: object) -> None | PostEndUserLedgerAdjustmentResponse200ResultEntryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                entry_type_0 = PostEndUserLedgerAdjustmentResponse200ResultEntryType0.from_dict(data)



                return entry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PostEndUserLedgerAdjustmentResponse200ResultEntryType0 | Unset, data)

        entry = _parse_entry(d.pop("entry", UNSET))


        currency = d.pop("currency", UNSET)

        balance = d.pop("balance", UNSET)

        post_end_user_ledger_adjustment_response_200_result = cls(
            document=document,
            entry=entry,
            currency=currency,
            balance=balance,
        )


        post_end_user_ledger_adjustment_response_200_result.additional_properties = d
        return post_end_user_ledger_adjustment_response_200_result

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
