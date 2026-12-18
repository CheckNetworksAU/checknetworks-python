from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_delivery import WebhookDelivery





T = TypeVar("T", bound="GetAllWebhookDeliveriesResponse200")



@_attrs_define
class GetAllWebhookDeliveriesResponse200:
    """ 
        Attributes:
            per_page (int):
            next_cursor (None | str): Pass back as `cursor` for the next page; `null` on the last page, a page that was not
                full, or a sorted list.
            results (list[WebhookDelivery]):
            total (int | Unset): Deliveries matching the query, counted no further than 10,000. Absent on a cursor page.
                Page numbers reach at most 10,000 deliveries (`page × perPage`); a deeper page is `422` on `page`, so walk
                further with `cursor`.
            total_is_bounded (bool | Unset): True when more than 10,000 deliveries match, so `total` reads 10,000. Absent on
                a cursor page.
            page (int | Unset): The page returned. Absent on a cursor page.
     """

    per_page: int
    next_cursor: None | str
    results: list[WebhookDelivery]
    total: int | Unset = UNSET
    total_is_bounded: bool | Unset = UNSET
    page: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_delivery import WebhookDelivery # noqa: PLC0415
        per_page = self.per_page

        next_cursor: None | str
        next_cursor = self.next_cursor

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        total = self.total

        total_is_bounded = self.total_is_bounded

        page = self.page


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "perPage": per_page,
            "nextCursor": next_cursor,
            "results": results,
        })
        if total is not UNSET:
            field_dict["total"] = total
        if total_is_bounded is not UNSET:
            field_dict["totalIsBounded"] = total_is_bounded
        if page is not UNSET:
            field_dict["page"] = page

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_delivery import WebhookDelivery # noqa: PLC0415
        d = dict(src_dict)
        per_page = d.pop("perPage")

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor"))


        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = WebhookDelivery.from_dict(results_item_data)



            results.append(results_item)


        total = d.pop("total", UNSET)

        total_is_bounded = d.pop("totalIsBounded", UNSET)

        page = d.pop("page", UNSET)

        get_all_webhook_deliveries_response_200 = cls(
            per_page=per_page,
            next_cursor=next_cursor,
            results=results,
            total=total,
            total_is_bounded=total_is_bounded,
            page=page,
        )


        get_all_webhook_deliveries_response_200.additional_properties = d
        return get_all_webhook_deliveries_response_200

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
