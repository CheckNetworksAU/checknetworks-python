from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_and_spending_sections_item_field import BillingAndSpendingSectionsItemField
from ..models.billing_and_spending_sections_item_field import check_billing_and_spending_sections_item_field
from typing import cast






T = TypeVar("T", bound="BillingAndSpendingSectionsItem")



@_attrs_define
class BillingAndSpendingSectionsItem:
    """ 
        Attributes:
            field (BillingAndSpendingSectionsItemField): The section's name, as `PUT` takes it. Example: paying.
            heading (str):  Example: Paying Your Bill.
            text (str): The section's wording, in plain text. A blank line starts a paragraph and `- ` a bullet. Example:
                Please pay each bill in full by its due date..
            own_wording (bool): Whether the wording is yours. `false` is ours, which follows any change we make to it.
                Example: False.
            added_from_settings (list[str]): The lines your settings add under the wording. You can't change them here.
                Example: ['You have 14 days from the date of a bill to pay it, unless we have agreed something else with you.
                The due date is on the bill.'].
     """

    field: BillingAndSpendingSectionsItemField
    heading: str
    text: str
    own_wording: bool
    added_from_settings: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        field: str = self.field

        heading = self.heading

        text = self.text

        own_wording = self.own_wording

        added_from_settings = self.added_from_settings




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "field": field,
            "heading": heading,
            "text": text,
            "ownWording": own_wording,
            "addedFromSettings": added_from_settings,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = check_billing_and_spending_sections_item_field(d.pop("field"))




        heading = d.pop("heading")

        text = d.pop("text")

        own_wording = d.pop("ownWording")

        added_from_settings = cast(list[str], d.pop("addedFromSettings"))


        billing_and_spending_sections_item = cls(
            field=field,
            heading=heading,
            text=text,
            own_wording=own_wording,
            added_from_settings=added_from_settings,
        )


        billing_and_spending_sections_item.additional_properties = d
        return billing_and_spending_sections_item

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
