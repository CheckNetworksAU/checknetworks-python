from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.decline_end_user_hardship_offer_body_method import check_decline_end_user_hardship_offer_body_method
from ..models.decline_end_user_hardship_offer_body_method import DeclineEndUserHardshipOfferBodyMethod
from typing import cast
import datetime






T = TypeVar("T", bound="DeclineEndUserHardshipOfferBody")



@_attrs_define
class DeclineEndUserHardshipOfferBody:
    """ 
        Attributes:
            answered_on (datetime.date): The day they told you. Not before the offer, and not in the future.
            method (DeclineEndUserHardshipOfferBodyMethod):
     """

    answered_on: datetime.date
    method: DeclineEndUserHardshipOfferBodyMethod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        answered_on = self.answered_on.isoformat()

        method: str = self.method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "answeredOn": answered_on,
            "method": method,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        answered_on = datetime.date.fromisoformat(d.pop("answeredOn"))




        method = check_decline_end_user_hardship_offer_body_method(d.pop("method"))




        decline_end_user_hardship_offer_body = cls(
            answered_on=answered_on,
            method=method,
        )


        decline_end_user_hardship_offer_body.additional_properties = d
        return decline_end_user_hardship_offer_body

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
