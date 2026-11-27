from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.summarise_cdrs_response_200_result_window import SummariseCdrsResponse200ResultWindow





T = TypeVar("T", bound="SummariseCdrsResponse200Result")



@_attrs_define
class SummariseCdrsResponse200Result:
    """ 
        Attributes:
            window (SummariseCdrsResponse200ResultWindow | Unset):
            calls (int | Unset):
            answered (int | Unset):
            minutes (float | Unset):
            cost_ex_gst (str | Unset):  Example: 12.40.
            cost_gst (str | Unset):  Example: 1.24.
            cost_inc_gst (str | Unset):  Example: 13.64.
            currency (str | Unset):  Example: AUD.
            answer_rate (float | None | Unset): Answered calls as a percentage of calls.
            average_seconds (float | None | Unset): The average length of an answered call.
     """

    window: SummariseCdrsResponse200ResultWindow | Unset = UNSET
    calls: int | Unset = UNSET
    answered: int | Unset = UNSET
    minutes: float | Unset = UNSET
    cost_ex_gst: str | Unset = UNSET
    cost_gst: str | Unset = UNSET
    cost_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    answer_rate: float | None | Unset = UNSET
    average_seconds: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.summarise_cdrs_response_200_result_window import SummariseCdrsResponse200ResultWindow # noqa: PLC0415
        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

        calls = self.calls

        answered = self.answered

        minutes = self.minutes

        cost_ex_gst = self.cost_ex_gst

        cost_gst = self.cost_gst

        cost_inc_gst = self.cost_inc_gst

        currency = self.currency

        answer_rate: float | None | Unset
        if isinstance(self.answer_rate, Unset):
            answer_rate = UNSET
        else:
            answer_rate = self.answer_rate

        average_seconds: float | None | Unset
        if isinstance(self.average_seconds, Unset):
            average_seconds = UNSET
        else:
            average_seconds = self.average_seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if window is not UNSET:
            field_dict["window"] = window
        if calls is not UNSET:
            field_dict["calls"] = calls
        if answered is not UNSET:
            field_dict["answered"] = answered
        if minutes is not UNSET:
            field_dict["minutes"] = minutes
        if cost_ex_gst is not UNSET:
            field_dict["costExGst"] = cost_ex_gst
        if cost_gst is not UNSET:
            field_dict["costGst"] = cost_gst
        if cost_inc_gst is not UNSET:
            field_dict["costIncGst"] = cost_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if answer_rate is not UNSET:
            field_dict["answerRate"] = answer_rate
        if average_seconds is not UNSET:
            field_dict["averageSeconds"] = average_seconds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.summarise_cdrs_response_200_result_window import SummariseCdrsResponse200ResultWindow # noqa: PLC0415
        d = dict(src_dict)
        _window = d.pop("window", UNSET)
        window: SummariseCdrsResponse200ResultWindow | Unset
        if isinstance(_window,  Unset):
            window = UNSET
        else:
            window = SummariseCdrsResponse200ResultWindow.from_dict(_window)




        calls = d.pop("calls", UNSET)

        answered = d.pop("answered", UNSET)

        minutes = d.pop("minutes", UNSET)

        cost_ex_gst = d.pop("costExGst", UNSET)

        cost_gst = d.pop("costGst", UNSET)

        cost_inc_gst = d.pop("costIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_answer_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        answer_rate = _parse_answer_rate(d.pop("answerRate", UNSET))


        def _parse_average_seconds(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        average_seconds = _parse_average_seconds(d.pop("averageSeconds", UNSET))


        summarise_cdrs_response_200_result = cls(
            window=window,
            calls=calls,
            answered=answered,
            minutes=minutes,
            cost_ex_gst=cost_ex_gst,
            cost_gst=cost_gst,
            cost_inc_gst=cost_inc_gst,
            currency=currency,
            answer_rate=answer_rate,
            average_seconds=average_seconds,
        )


        summarise_cdrs_response_200_result.additional_properties = d
        return summarise_cdrs_response_200_result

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
