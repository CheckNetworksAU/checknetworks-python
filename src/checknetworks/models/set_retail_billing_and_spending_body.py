from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.set_retail_billing_and_spending_body_sections import SetRetailBillingAndSpendingBodySections





T = TypeVar("T", bound="SetRetailBillingAndSpendingBody")



@_attrs_define
class SetRetailBillingAndSpendingBody:
    """ 
        Attributes:
            sections (SetRetailBillingAndSpendingBodySections): Section name to wording, up to 6,000 characters each. The
                names are the `field` values that `GET` returns. Any other name is refused. Example: {'paying': 'Please pay each
                bill in full by its due date.'}.
     """

    sections: SetRetailBillingAndSpendingBodySections
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_retail_billing_and_spending_body_sections import SetRetailBillingAndSpendingBodySections # noqa: PLC0415
        sections = self.sections.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sections": sections,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_retail_billing_and_spending_body_sections import SetRetailBillingAndSpendingBodySections # noqa: PLC0415
        d = dict(src_dict)
        sections = SetRetailBillingAndSpendingBodySections.from_dict(d.pop("sections"))




        set_retail_billing_and_spending_body = cls(
            sections=sections,
        )


        set_retail_billing_and_spending_body.additional_properties = d
        return set_retail_billing_and_spending_body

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
