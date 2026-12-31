from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.billing_and_spending_sections_item import BillingAndSpendingSectionsItem





T = TypeVar("T", bound="BillingAndSpending")



@_attrs_define
class BillingAndSpending:
    """ What your end users read about their bills and how to keep track of what they spend.

        Attributes:
            url (None | str): The page on your end-user portal. `null` while your portal is off or has no domain. A first
                bill then has the PDF attached instead. Example: https://portal.example.com/billing-and-spending.
            sections (list[BillingAndSpendingSectionsItem]): The sections, in page order.
     """

    url: None | str
    sections: list[BillingAndSpendingSectionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_and_spending_sections_item import BillingAndSpendingSectionsItem # noqa: PLC0415
        url: None | str
        url = self.url

        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "sections": sections,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_and_spending_sections_item import BillingAndSpendingSectionsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))


        sections = []
        _sections = d.pop("sections")
        for sections_item_data in (_sections):
            sections_item = BillingAndSpendingSectionsItem.from_dict(sections_item_data)



            sections.append(sections_item)


        billing_and_spending = cls(
            url=url,
            sections=sections,
        )


        billing_and_spending.additional_properties = d
        return billing_and_spending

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
