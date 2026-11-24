from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.invoice_dispute import InvoiceDispute





T = TypeVar("T", bound="ListInvoiceDisputesForInvoiceResponse200")



@_attrs_define
class ListInvoiceDisputesForInvoiceResponse200:
    """ 
        Attributes:
            results (list[InvoiceDispute] | Unset):
            can_dispute (bool | Unset):
            refusal (None | str | Unset):
            disputable (str | Unset): The most a new dispute may be for, with GST.
            window_closes_at (datetime.datetime | None | Unset):
            currency (str | Unset):
     """

    results: list[InvoiceDispute] | Unset = UNSET
    can_dispute: bool | Unset = UNSET
    refusal: None | str | Unset = UNSET
    disputable: str | Unset = UNSET
    window_closes_at: datetime.datetime | None | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.invoice_dispute import InvoiceDispute # noqa: PLC0415
        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)



        can_dispute = self.can_dispute

        refusal: None | str | Unset
        if isinstance(self.refusal, Unset):
            refusal = UNSET
        else:
            refusal = self.refusal

        disputable = self.disputable

        window_closes_at: None | str | Unset
        if isinstance(self.window_closes_at, Unset):
            window_closes_at = UNSET
        elif isinstance(self.window_closes_at, datetime.datetime):
            window_closes_at = self.window_closes_at.isoformat()
        else:
            window_closes_at = self.window_closes_at

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if results is not UNSET:
            field_dict["results"] = results
        if can_dispute is not UNSET:
            field_dict["canDispute"] = can_dispute
        if refusal is not UNSET:
            field_dict["refusal"] = refusal
        if disputable is not UNSET:
            field_dict["disputable"] = disputable
        if window_closes_at is not UNSET:
            field_dict["windowClosesAt"] = window_closes_at
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_dispute import InvoiceDispute # noqa: PLC0415
        d = dict(src_dict)
        _results = d.pop("results", UNSET)
        results: list[InvoiceDispute] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = InvoiceDispute.from_dict(results_item_data)



                results.append(results_item)


        can_dispute = d.pop("canDispute", UNSET)

        def _parse_refusal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refusal = _parse_refusal(d.pop("refusal", UNSET))


        disputable = d.pop("disputable", UNSET)

        def _parse_window_closes_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                window_closes_at_type_0 = datetime.datetime.fromisoformat(data)



                return window_closes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        window_closes_at = _parse_window_closes_at(d.pop("windowClosesAt", UNSET))


        currency = d.pop("currency", UNSET)

        list_invoice_disputes_for_invoice_response_200 = cls(
            results=results,
            can_dispute=can_dispute,
            refusal=refusal,
            disputable=disputable,
            window_closes_at=window_closes_at,
            currency=currency,
        )


        list_invoice_disputes_for_invoice_response_200.additional_properties = d
        return list_invoice_disputes_for_invoice_response_200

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
