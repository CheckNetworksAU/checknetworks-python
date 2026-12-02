from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.service_usage import ServiceUsage





T = TypeVar("T", bound="GetUsageSummaryResponse200")



@_attrs_define
class GetUsageSummaryResponse200:
    """ 
        Attributes:
            total (int): Every row that matches, across all pages.
            page (int):
            per_page (int):
            from_ (datetime.date):
            to (datetime.date):
            time_zone (str): The time zone the period's days are counted in. Example: Australia/Brisbane.
            currency (str):  Example: AUD.
            results (list[ServiceUsage]):
     """

    total: int
    page: int
    per_page: int
    from_: datetime.date
    to: datetime.date
    time_zone: str
    currency: str
    results: list[ServiceUsage]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_usage import ServiceUsage # noqa: PLC0415
        total = self.total

        page = self.page

        per_page = self.per_page

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        time_zone = self.time_zone

        currency = self.currency

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "page": page,
            "perPage": per_page,
            "from": from_,
            "to": to,
            "timeZone": time_zone,
            "currency": currency,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_usage import ServiceUsage # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        time_zone = d.pop("timeZone")

        currency = d.pop("currency")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = ServiceUsage.from_dict(results_item_data)



            results.append(results_item)


        get_usage_summary_response_200 = cls(
            total=total,
            page=page,
            per_page=per_page,
            from_=from_,
            to=to,
            time_zone=time_zone,
            currency=currency,
            results=results,
        )


        get_usage_summary_response_200.additional_properties = d
        return get_usage_summary_response_200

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
