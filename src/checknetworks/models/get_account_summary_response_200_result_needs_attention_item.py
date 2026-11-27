from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_account_summary_response_200_result_needs_attention_item_key import check_get_account_summary_response_200_result_needs_attention_item_key
from ..models.get_account_summary_response_200_result_needs_attention_item_key import GetAccountSummaryResponse200ResultNeedsAttentionItemKey
from typing import cast






T = TypeVar("T", bound="GetAccountSummaryResponse200ResultNeedsAttentionItem")



@_attrs_define
class GetAccountSummaryResponse200ResultNeedsAttentionItem:
    """ 
        Attributes:
            key (GetAccountSummaryResponse200ResultNeedsAttentionItemKey):
            label (str):  Example: Order Awaiting Action.
            count (int):
            link (None | str): The list filtered to this group, e.g. `/data/orders?needsAttention=orderAwaitingAction`.
                Example: /data/services?needsAttention=suspended.
     """

    key: GetAccountSummaryResponse200ResultNeedsAttentionItemKey
    label: str
    count: int
    link: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key: str = self.key

        label = self.label

        count = self.count

        link: None | str
        link = self.link


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "label": label,
            "count": count,
            "link": link,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = check_get_account_summary_response_200_result_needs_attention_item_key(d.pop("key"))




        label = d.pop("label")

        count = d.pop("count")

        def _parse_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        link = _parse_link(d.pop("link"))


        get_account_summary_response_200_result_needs_attention_item = cls(
            key=key,
            label=label,
            count=count,
            link=link,
        )


        get_account_summary_response_200_result_needs_attention_item.additional_properties = d
        return get_account_summary_response_200_result_needs_attention_item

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
