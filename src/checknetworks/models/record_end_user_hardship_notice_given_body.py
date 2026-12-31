from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_end_user_hardship_notice_given_body_method import check_record_end_user_hardship_notice_given_body_method
from ..models.record_end_user_hardship_notice_given_body_method import RecordEndUserHardshipNoticeGivenBodyMethod
from typing import cast
import datetime






T = TypeVar("T", bound="RecordEndUserHardshipNoticeGivenBody")



@_attrs_define
class RecordEndUserHardshipNoticeGivenBody:
    """ 
        Attributes:
            given_on (datetime.date): Not in the future.
            method (RecordEndUserHardshipNoticeGivenBodyMethod):
     """

    given_on: datetime.date
    method: RecordEndUserHardshipNoticeGivenBodyMethod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        given_on = self.given_on.isoformat()

        method: str = self.method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "givenOn": given_on,
            "method": method,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        given_on = datetime.date.fromisoformat(d.pop("givenOn"))




        method = check_record_end_user_hardship_notice_given_body_method(d.pop("method"))




        record_end_user_hardship_notice_given_body = cls(
            given_on=given_on,
            method=method,
        )


        record_end_user_hardship_notice_given_body.additional_properties = d
        return record_end_user_hardship_notice_given_body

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
