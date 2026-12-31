from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_end_user_hardship_review_body_method import check_record_end_user_hardship_review_body_method
from ..models.record_end_user_hardship_review_body_method import RecordEndUserHardshipReviewBodyMethod
from typing import cast
import datetime






T = TypeVar("T", bound="RecordEndUserHardshipReviewBody")



@_attrs_define
class RecordEndUserHardshipReviewBody:
    """ 
        Attributes:
            requested_on (datetime.date): The day they told you. Not in the future.
            method (RecordEndUserHardshipReviewBodyMethod):
            reason (str): What has changed for them.
     """

    requested_on: datetime.date
    method: RecordEndUserHardshipReviewBodyMethod
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        requested_on = self.requested_on.isoformat()

        method: str = self.method

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "requestedOn": requested_on,
            "method": method,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requested_on = datetime.date.fromisoformat(d.pop("requestedOn"))




        method = check_record_end_user_hardship_review_body_method(d.pop("method"))




        reason = d.pop("reason")

        record_end_user_hardship_review_body = cls(
            requested_on=requested_on,
            method=method,
            reason=reason,
        )


        record_end_user_hardship_review_body.additional_properties = d
        return record_end_user_hardship_review_body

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
