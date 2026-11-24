from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RetailNoticeTokensItem")



@_attrs_define
class RetailNoticeTokensItem:
    """ 
        Attributes:
            placeholder (str | Unset):  Example: {{ invoice_number }}.
            label (str | Unset):  Example: Invoice number.
            required (bool | Unset):  Example: True.
     """

    placeholder: str | Unset = UNSET
    label: str | Unset = UNSET
    required: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        placeholder = self.placeholder

        label = self.label

        required = self.required


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if placeholder is not UNSET:
            field_dict["placeholder"] = placeholder
        if label is not UNSET:
            field_dict["label"] = label
        if required is not UNSET:
            field_dict["required"] = required

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        placeholder = d.pop("placeholder", UNSET)

        label = d.pop("label", UNSET)

        required = d.pop("required", UNSET)

        retail_notice_tokens_item = cls(
            placeholder=placeholder,
            label=label,
            required=required,
        )


        retail_notice_tokens_item.additional_properties = d
        return retail_notice_tokens_item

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
