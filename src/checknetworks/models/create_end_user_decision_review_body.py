from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserDecisionReviewBody")



@_attrs_define
class CreateEndUserDecisionReviewBody:
    """ 
        Attributes:
            asked_how (str): How they asked you. Example: By phone.
            asked_on (datetime.date | None | Unset): The day they asked. Today when left out. Not in the future.
            complete_by (datetime.date | None | Unset): The day you will finish by. 5 working days from today when left out.
            reason (None | str | Unset): What they asked you to consider.
     """

    asked_how: str
    asked_on: datetime.date | None | Unset = UNSET
    complete_by: datetime.date | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        asked_how = self.asked_how

        asked_on: None | str | Unset
        if isinstance(self.asked_on, Unset):
            asked_on = UNSET
        elif isinstance(self.asked_on, datetime.date):
            asked_on = self.asked_on.isoformat()
        else:
            asked_on = self.asked_on

        complete_by: None | str | Unset
        if isinstance(self.complete_by, Unset):
            complete_by = UNSET
        elif isinstance(self.complete_by, datetime.date):
            complete_by = self.complete_by.isoformat()
        else:
            complete_by = self.complete_by

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "askedHow": asked_how,
        })
        if asked_on is not UNSET:
            field_dict["askedOn"] = asked_on
        if complete_by is not UNSET:
            field_dict["completeBy"] = complete_by
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asked_how = d.pop("askedHow")

        def _parse_asked_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                asked_on_type_0 = datetime.date.fromisoformat(data)



                return asked_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        asked_on = _parse_asked_on(d.pop("askedOn", UNSET))


        def _parse_complete_by(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                complete_by_type_0 = datetime.date.fromisoformat(data)



                return complete_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        complete_by = _parse_complete_by(d.pop("completeBy", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        create_end_user_decision_review_body = cls(
            asked_how=asked_how,
            asked_on=asked_on,
            complete_by=complete_by,
            reason=reason,
        )


        create_end_user_decision_review_body.additional_properties = d
        return create_end_user_decision_review_body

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
