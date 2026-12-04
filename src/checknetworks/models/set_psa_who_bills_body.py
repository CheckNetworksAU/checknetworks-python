from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_psa_who_bills_body_who_bills import check_set_psa_who_bills_body_who_bills
from ..models.set_psa_who_bills_body_who_bills import SetPsaWhoBillsBodyWhoBills
from typing import cast






T = TypeVar("T", bound="SetPsaWhoBillsBody")



@_attrs_define
class SetPsaWhoBillsBody:
    """ 
        Attributes:
            who_bills (SetPsaWhoBillsBodyWhoBills):
     """

    who_bills: SetPsaWhoBillsBodyWhoBills
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        who_bills: str = self.who_bills


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "whoBills": who_bills,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        who_bills = check_set_psa_who_bills_body_who_bills(d.pop("whoBills"))




        set_psa_who_bills_body = cls(
            who_bills=who_bills,
        )


        set_psa_who_bills_body.additional_properties = d
        return set_psa_who_bills_body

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
