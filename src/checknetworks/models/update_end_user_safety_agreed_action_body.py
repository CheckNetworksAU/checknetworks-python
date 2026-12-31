from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateEndUserSafetyAgreedActionBody")



@_attrs_define
class UpdateEndUserSafetyAgreedActionBody:
    """ 
        Attributes:
            action (str | Unset):
            agreed_on (datetime.date | Unset):
            done_on (datetime.date | None | Unset): When it was done, no earlier than `agreedOn`. Null puts it back to still
                to do.
     """

    action: str | Unset = UNSET
    agreed_on: datetime.date | Unset = UNSET
    done_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action = self.action

        agreed_on: str | Unset = UNSET
        if not isinstance(self.agreed_on, Unset):
            agreed_on = self.agreed_on.isoformat()

        done_on: None | str | Unset
        if isinstance(self.done_on, Unset):
            done_on = UNSET
        elif isinstance(self.done_on, datetime.date):
            done_on = self.done_on.isoformat()
        else:
            done_on = self.done_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if action is not UNSET:
            field_dict["action"] = action
        if agreed_on is not UNSET:
            field_dict["agreedOn"] = agreed_on
        if done_on is not UNSET:
            field_dict["doneOn"] = done_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action", UNSET)

        _agreed_on = d.pop("agreedOn", UNSET)
        agreed_on: datetime.date | Unset
        if isinstance(_agreed_on,  Unset):
            agreed_on = UNSET
        else:
            agreed_on = datetime.date.fromisoformat(_agreed_on)




        def _parse_done_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                done_on_type_0 = datetime.date.fromisoformat(data)



                return done_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        done_on = _parse_done_on(d.pop("doneOn", UNSET))


        update_end_user_safety_agreed_action_body = cls(
            action=action,
            agreed_on=agreed_on,
            done_on=done_on,
        )


        update_end_user_safety_agreed_action_body.additional_properties = d
        return update_end_user_safety_agreed_action_body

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
