from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.end_user_dispute import EndUserDispute





T = TypeVar("T", bound="ListEndUserInvoiceDisputesResponse200")



@_attrs_define
class ListEndUserInvoiceDisputesResponse200:
    """ 
        Attributes:
            results (list[EndUserDispute]):
            can_dispute (bool):
            refusal (None | str): Why a new dispute would be refused, in words the end user can read.
            disputable (str): The most a new dispute may be for, with GST. Example: 99.00.
            window_closes_at (datetime.datetime | None):
            currency (str):  Example: AUD.
     """

    results: list[EndUserDispute]
    can_dispute: bool
    refusal: None | str
    disputable: str
    window_closes_at: datetime.datetime | None
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_dispute import EndUserDispute # noqa: PLC0415
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        can_dispute = self.can_dispute

        refusal: None | str
        refusal = self.refusal

        disputable = self.disputable

        window_closes_at: None | str
        if isinstance(self.window_closes_at, datetime.datetime):
            window_closes_at = self.window_closes_at.isoformat()
        else:
            window_closes_at = self.window_closes_at

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "canDispute": can_dispute,
            "refusal": refusal,
            "disputable": disputable,
            "windowClosesAt": window_closes_at,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_dispute import EndUserDispute # noqa: PLC0415
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = EndUserDispute.from_dict(results_item_data)



            results.append(results_item)


        can_dispute = d.pop("canDispute")

        def _parse_refusal(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        refusal = _parse_refusal(d.pop("refusal"))


        disputable = d.pop("disputable")

        def _parse_window_closes_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                window_closes_at_type_0 = datetime.datetime.fromisoformat(data)



                return window_closes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        window_closes_at = _parse_window_closes_at(d.pop("windowClosesAt"))


        currency = d.pop("currency")

        list_end_user_invoice_disputes_response_200 = cls(
            results=results,
            can_dispute=can_dispute,
            refusal=refusal,
            disputable=disputable,
            window_closes_at=window_closes_at,
            currency=currency,
        )


        list_end_user_invoice_disputes_response_200.additional_properties = d
        return list_end_user_invoice_disputes_response_200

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
