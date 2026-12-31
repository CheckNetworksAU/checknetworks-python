from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.suspend_end_user_body_reason_type import check_suspend_end_user_body_reason_type
from ..models.suspend_end_user_body_reason_type import SuspendEndUserBodyReasonType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SuspendEndUserBody")



@_attrs_define
class SuspendEndUserBody:
    """ 
        Attributes:
            reason (str): Why, shown on the end user as `suspendReason`. Example: Unpaid since March.
            reason_type (SuspendEndUserBodyReasonType): Why you are suspending them. `nonPayment` and
                `fraudOrCreditRisk` email the end user the suspension notice;
                `other` sends none. Carried on the
                `endUser.suspended` webhook.
                 Example: nonPayment.
            hardship_check (None | str | Unset): How you checked whether they are in financial hardship.
                Required when `reasonType` is `nonPayment` or
                `fraudOrCreditRisk`, and kept with the suspension.
                 Example: Called on 3 March and asked if they were having trouble paying.
            notice_confirmed (bool | None | Unset): Send `true` to confirm that you gave the end user at least 5
                working days' written notice. Required with `nonPayment` for
                an end user you bill yourself, and kept with the suspension.
            notice_given_on (datetime.date | None | Unset): The day you gave that notice, if you want it kept. We don't
                check it.
            not_about_debt (bool | None | Unset): Send `true` to confirm that a suspension for `other` is not
                about the end user's overdue bill. Kept with the suspension.
     """

    reason: str
    reason_type: SuspendEndUserBodyReasonType
    hardship_check: None | str | Unset = UNSET
    notice_confirmed: bool | None | Unset = UNSET
    notice_given_on: datetime.date | None | Unset = UNSET
    not_about_debt: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        reason_type: str = self.reason_type

        hardship_check: None | str | Unset
        if isinstance(self.hardship_check, Unset):
            hardship_check = UNSET
        else:
            hardship_check = self.hardship_check

        notice_confirmed: bool | None | Unset
        if isinstance(self.notice_confirmed, Unset):
            notice_confirmed = UNSET
        else:
            notice_confirmed = self.notice_confirmed

        notice_given_on: None | str | Unset
        if isinstance(self.notice_given_on, Unset):
            notice_given_on = UNSET
        elif isinstance(self.notice_given_on, datetime.date):
            notice_given_on = self.notice_given_on.isoformat()
        else:
            notice_given_on = self.notice_given_on

        not_about_debt: bool | None | Unset
        if isinstance(self.not_about_debt, Unset):
            not_about_debt = UNSET
        else:
            not_about_debt = self.not_about_debt


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "reasonType": reason_type,
        })
        if hardship_check is not UNSET:
            field_dict["hardshipCheck"] = hardship_check
        if notice_confirmed is not UNSET:
            field_dict["noticeConfirmed"] = notice_confirmed
        if notice_given_on is not UNSET:
            field_dict["noticeGivenOn"] = notice_given_on
        if not_about_debt is not UNSET:
            field_dict["notAboutDebt"] = not_about_debt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        reason_type = check_suspend_end_user_body_reason_type(d.pop("reasonType"))




        def _parse_hardship_check(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hardship_check = _parse_hardship_check(d.pop("hardshipCheck", UNSET))


        def _parse_notice_confirmed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        notice_confirmed = _parse_notice_confirmed(d.pop("noticeConfirmed", UNSET))


        def _parse_notice_given_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                notice_given_on_type_0 = datetime.date.fromisoformat(data)



                return notice_given_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        notice_given_on = _parse_notice_given_on(d.pop("noticeGivenOn", UNSET))


        def _parse_not_about_debt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        not_about_debt = _parse_not_about_debt(d.pop("notAboutDebt", UNSET))


        suspend_end_user_body = cls(
            reason=reason,
            reason_type=reason_type,
            hardship_check=hardship_check,
            notice_confirmed=notice_confirmed,
            notice_given_on=notice_given_on,
            not_about_debt=not_about_debt,
        )


        suspend_end_user_body.additional_properties = d
        return suspend_end_user_body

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
