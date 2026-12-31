from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_notice_given_method_type_1 import check_hardship_notice_given_method_type_1
from ..models.hardship_notice_given_method_type_1 import HardshipNoticeGivenMethodType1
from ..models.hardship_notice_given_method_type_2_type_1 import check_hardship_notice_given_method_type_2_type_1
from ..models.hardship_notice_given_method_type_2_type_1 import HardshipNoticeGivenMethodType2Type1
from ..models.hardship_notice_given_method_type_3_type_1 import check_hardship_notice_given_method_type_3_type_1
from ..models.hardship_notice_given_method_type_3_type_1 import HardshipNoticeGivenMethodType3Type1
from ..models.hardship_notice_kind import check_hardship_notice_kind
from ..models.hardship_notice_kind import HardshipNoticeKind
from ..models.hardship_notice_proposed_action_type_1 import check_hardship_notice_proposed_action_type_1
from ..models.hardship_notice_proposed_action_type_1 import HardshipNoticeProposedActionType1
from ..models.hardship_notice_proposed_action_type_2_type_1 import check_hardship_notice_proposed_action_type_2_type_1
from ..models.hardship_notice_proposed_action_type_2_type_1 import HardshipNoticeProposedActionType2Type1
from ..models.hardship_notice_proposed_action_type_3_type_1 import check_hardship_notice_proposed_action_type_3_type_1
from ..models.hardship_notice_proposed_action_type_3_type_1 import HardshipNoticeProposedActionType3Type1
from ..models.hardship_notice_status import check_hardship_notice_status
from ..models.hardship_notice_status import HardshipNoticeStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="HardshipNotice")



@_attrs_define
class HardshipNotice:
    """ A copy of a notice to an end user about financial hardship.

        Attributes:
            kind (HardshipNoticeKind | Unset):
            reference (str | Unset):
            subject (str | Unset):
            body (str | Unset): What it said, as plain text.
            status (HardshipNoticeStatus | Unset):
            proposed_action (HardshipNoticeProposedActionType1 | HardshipNoticeProposedActionType2Type1 |
                HardshipNoticeProposedActionType3Type1 | None | Unset): For a notice of credit action, the action it names.
            action_on (datetime.date | None | Unset): The first day that action may happen.
            given_on (datetime.date | None | Unset): The day you gave it to them yourself, when our email did not reach
                them.
            given_method (HardshipNoticeGivenMethodType1 | HardshipNoticeGivenMethodType2Type1 |
                HardshipNoticeGivenMethodType3Type1 | None | Unset):
            created_at (datetime.datetime | Unset):
     """

    kind: HardshipNoticeKind | Unset = UNSET
    reference: str | Unset = UNSET
    subject: str | Unset = UNSET
    body: str | Unset = UNSET
    status: HardshipNoticeStatus | Unset = UNSET
    proposed_action: HardshipNoticeProposedActionType1 | HardshipNoticeProposedActionType2Type1 | HardshipNoticeProposedActionType3Type1 | None | Unset = UNSET
    action_on: datetime.date | None | Unset = UNSET
    given_on: datetime.date | None | Unset = UNSET
    given_method: HardshipNoticeGivenMethodType1 | HardshipNoticeGivenMethodType2Type1 | HardshipNoticeGivenMethodType3Type1 | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        reference = self.reference

        subject = self.subject

        body = self.body

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        proposed_action: None | str | Unset
        if isinstance(self.proposed_action, Unset):
            proposed_action = UNSET
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        else:
            proposed_action = self.proposed_action

        action_on: None | str | Unset
        if isinstance(self.action_on, Unset):
            action_on = UNSET
        elif isinstance(self.action_on, datetime.date):
            action_on = self.action_on.isoformat()
        else:
            action_on = self.action_on

        given_on: None | str | Unset
        if isinstance(self.given_on, Unset):
            given_on = UNSET
        elif isinstance(self.given_on, datetime.date):
            given_on = self.given_on.isoformat()
        else:
            given_on = self.given_on

        given_method: None | str | Unset
        if isinstance(self.given_method, Unset):
            given_method = UNSET
        elif isinstance(self.given_method, str):
            given_method = self.given_method
        elif isinstance(self.given_method, str):
            given_method = self.given_method
        elif isinstance(self.given_method, str):
            given_method = self.given_method
        else:
            given_method = self.given_method

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if kind is not UNSET:
            field_dict["kind"] = kind
        if reference is not UNSET:
            field_dict["reference"] = reference
        if subject is not UNSET:
            field_dict["subject"] = subject
        if body is not UNSET:
            field_dict["body"] = body
        if status is not UNSET:
            field_dict["status"] = status
        if proposed_action is not UNSET:
            field_dict["proposedAction"] = proposed_action
        if action_on is not UNSET:
            field_dict["actionOn"] = action_on
        if given_on is not UNSET:
            field_dict["givenOn"] = given_on
        if given_method is not UNSET:
            field_dict["givenMethod"] = given_method
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: HardshipNoticeKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_hardship_notice_kind(_kind)




        reference = d.pop("reference", UNSET)

        subject = d.pop("subject", UNSET)

        body = d.pop("body", UNSET)

        _status = d.pop("status", UNSET)
        status: HardshipNoticeStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_hardship_notice_status(_status)




        def _parse_proposed_action(data: object) -> HardshipNoticeProposedActionType1 | HardshipNoticeProposedActionType2Type1 | HardshipNoticeProposedActionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_1 = check_hardship_notice_proposed_action_type_1(data)



                return proposed_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_2_type_1 = check_hardship_notice_proposed_action_type_2_type_1(data)



                return proposed_action_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_3_type_1 = check_hardship_notice_proposed_action_type_3_type_1(data)



                return proposed_action_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipNoticeProposedActionType1 | HardshipNoticeProposedActionType2Type1 | HardshipNoticeProposedActionType3Type1 | None | Unset, data)

        proposed_action = _parse_proposed_action(d.pop("proposedAction", UNSET))


        def _parse_action_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_on_type_0 = datetime.date.fromisoformat(data)



                return action_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        action_on = _parse_action_on(d.pop("actionOn", UNSET))


        def _parse_given_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                given_on_type_0 = datetime.date.fromisoformat(data)



                return given_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        given_on = _parse_given_on(d.pop("givenOn", UNSET))


        def _parse_given_method(data: object) -> HardshipNoticeGivenMethodType1 | HardshipNoticeGivenMethodType2Type1 | HardshipNoticeGivenMethodType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                given_method_type_1 = check_hardship_notice_given_method_type_1(data)



                return given_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                given_method_type_2_type_1 = check_hardship_notice_given_method_type_2_type_1(data)



                return given_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                given_method_type_3_type_1 = check_hardship_notice_given_method_type_3_type_1(data)



                return given_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipNoticeGivenMethodType1 | HardshipNoticeGivenMethodType2Type1 | HardshipNoticeGivenMethodType3Type1 | None | Unset, data)

        given_method = _parse_given_method(d.pop("givenMethod", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        hardship_notice = cls(
            kind=kind,
            reference=reference,
            subject=subject,
            body=body,
            status=status,
            proposed_action=proposed_action,
            action_on=action_on,
            given_on=given_on,
            given_method=given_method,
            created_at=created_at,
        )


        hardship_notice.additional_properties = d
        return hardship_notice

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
