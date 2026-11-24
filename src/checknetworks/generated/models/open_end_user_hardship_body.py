from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.open_end_user_hardship_body_status import check_open_end_user_hardship_body_status
from ..models.open_end_user_hardship_body_status import OpenEndUserHardshipBodyStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OpenEndUserHardshipBody")



@_attrs_define
class OpenEndUserHardshipBody:
    """ 
        Attributes:
            options (list[str]):
            status (OpenEndUserHardshipBodyStatus):
            pause_autopay (bool | Unset):  Default: True.
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset):
            reason (None | str | Unset):
            notes (None | str | Unset):
            instalment_amount (None | str | Unset): Dollar string.
            instalment_count (int | None | Unset):
            relief_amount (None | str | Unset): Dollar string.
     """

    options: list[str]
    status: OpenEndUserHardshipBodyStatus
    pause_autopay: bool | Unset = True
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    instalment_amount: None | str | Unset = UNSET
    instalment_count: int | None | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        options = self.options



        status: str = self.status

        pause_autopay = self.pause_autopay

        review_on: None | str | Unset
        if isinstance(self.review_on, Unset):
            review_on = UNSET
        elif isinstance(self.review_on, datetime.date):
            review_on = self.review_on.isoformat()
        else:
            review_on = self.review_on

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        instalment_amount: None | str | Unset
        if isinstance(self.instalment_amount, Unset):
            instalment_amount = UNSET
        else:
            instalment_amount = self.instalment_amount

        instalment_count: int | None | Unset
        if isinstance(self.instalment_count, Unset):
            instalment_count = UNSET
        else:
            instalment_count = self.instalment_count

        relief_amount: None | str | Unset
        if isinstance(self.relief_amount, Unset):
            relief_amount = UNSET
        else:
            relief_amount = self.relief_amount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "options": options,
            "status": status,
        })
        if pause_autopay is not UNSET:
            field_dict["pauseAutopay"] = pause_autopay
        if review_on is not UNSET:
            field_dict["reviewOn"] = review_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if instalment_amount is not UNSET:
            field_dict["instalmentAmount"] = instalment_amount
        if instalment_count is not UNSET:
            field_dict["instalmentCount"] = instalment_count
        if relief_amount is not UNSET:
            field_dict["reliefAmount"] = relief_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        options = cast(list[str], d.pop("options"))


        status = check_open_end_user_hardship_body_status(d.pop("status"))




        pause_autopay = d.pop("pauseAutopay", UNSET)

        def _parse_review_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_on_type_0 = datetime.date.fromisoformat(data)



                return review_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        review_on = _parse_review_on(d.pop("reviewOn", UNSET))


        def _parse_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        ends_on = _parse_ends_on(d.pop("endsOn", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_instalment_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instalment_amount = _parse_instalment_amount(d.pop("instalmentAmount", UNSET))


        def _parse_instalment_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instalment_count = _parse_instalment_count(d.pop("instalmentCount", UNSET))


        def _parse_relief_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relief_amount = _parse_relief_amount(d.pop("reliefAmount", UNSET))


        open_end_user_hardship_body = cls(
            options=options,
            status=status,
            pause_autopay=pause_autopay,
            review_on=review_on,
            ends_on=ends_on,
            reason=reason,
            notes=notes,
            instalment_amount=instalment_amount,
            instalment_count=instalment_count,
            relief_amount=relief_amount,
        )


        open_end_user_hardship_body.additional_properties = d
        return open_end_user_hardship_body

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
