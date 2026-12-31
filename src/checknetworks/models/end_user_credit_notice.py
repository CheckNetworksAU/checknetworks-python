from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_credit_notice_given_by import check_end_user_credit_notice_given_by
from ..models.end_user_credit_notice_given_by import EndUserCreditNoticeGivenBy
from ..models.end_user_credit_notice_kind import check_end_user_credit_notice_kind
from ..models.end_user_credit_notice_kind import EndUserCreditNoticeKind
from typing import cast
import datetime






T = TypeVar("T", bound="EndUserCreditNotice")



@_attrs_define
class EndUserCreditNotice:
    """ A notice an end user was given before their services are suspended or ended for non-payment.

        Attributes:
            kind (EndUserCreditNoticeKind):
            issued_on (datetime.date): The day it was given. Example: 2026-03-02.
            earliest_action_on (datetime.date): The first day you may act on it, 5 working days after it was given. Example:
                2026-03-09.
            given_by (EndUserCreditNoticeGivenBy): `platform` when we emailed it, `you` when you recorded one you gave
                yourself.
            method (None | str): How you gave it. Null for one we emailed. Example: By letter to their billing address.
            reached (bool): False when our email didn't reach them. A notice that didn't reach them allows nothing.
     """

    kind: EndUserCreditNoticeKind
    issued_on: datetime.date
    earliest_action_on: datetime.date
    given_by: EndUserCreditNoticeGivenBy
    method: None | str
    reached: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        issued_on = self.issued_on.isoformat()

        earliest_action_on = self.earliest_action_on.isoformat()

        given_by: str = self.given_by

        method: None | str
        method = self.method

        reached = self.reached


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "issuedOn": issued_on,
            "earliestActionOn": earliest_action_on,
            "givenBy": given_by,
            "method": method,
            "reached": reached,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_end_user_credit_notice_kind(d.pop("kind"))




        issued_on = datetime.date.fromisoformat(d.pop("issuedOn"))




        earliest_action_on = datetime.date.fromisoformat(d.pop("earliestActionOn"))




        given_by = check_end_user_credit_notice_given_by(d.pop("givenBy"))




        def _parse_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        method = _parse_method(d.pop("method"))


        reached = d.pop("reached")

        end_user_credit_notice = cls(
            kind=kind,
            issued_on=issued_on,
            earliest_action_on=earliest_action_on,
            given_by=given_by,
            method=method,
            reached=reached,
        )


        end_user_credit_notice.additional_properties = d
        return end_user_credit_notice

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
