from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostCreateQuoteBody")



@_attrs_define
class PostCreateQuoteBody:
    """ 
        Attributes:
            loc_id (str): NBN Location ID for the site/premises the quote is for
            rsp_reference (str | Unset): RSP Reference ID, specified by the Access Seeker
     """

    loc_id: str
    rsp_reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        loc_id = self.loc_id

        rsp_reference = self.rsp_reference


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
        })
        if rsp_reference is not UNSET:
            field_dict["rspReference"] = rsp_reference

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loc_id = d.pop("locId")

        rsp_reference = d.pop("rspReference", UNSET)

        post_create_quote_body = cls(
            loc_id=loc_id,
            rsp_reference=rsp_reference,
        )


        post_create_quote_body.additional_properties = d
        return post_create_quote_body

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
