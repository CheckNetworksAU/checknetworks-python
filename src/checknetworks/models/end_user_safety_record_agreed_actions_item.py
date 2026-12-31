from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserSafetyRecordAgreedActionsItem")



@_attrs_define
class EndUserSafetyRecordAgreedActionsItem:
    """ 
        Attributes:
            id (UUID):
            action (str):
            agreed_on (datetime.date):
            done_on (datetime.date | None | Unset): Null while it is still to do.
     """

    id: UUID
    action: str
    agreed_on: datetime.date
    done_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        action = self.action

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
            "id": id,
            "action": action,
            "agreedOn": agreed_on,
        })
        if done_on is not UNSET:
            field_dict["doneOn"] = done_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        action = d.pop("action")

        agreed_on = datetime.date.fromisoformat(d.pop("agreedOn"))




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


        end_user_safety_record_agreed_actions_item = cls(
            id=id,
            action=action,
            agreed_on=agreed_on,
            done_on=done_on,
        )


        end_user_safety_record_agreed_actions_item.additional_properties = d
        return end_user_safety_record_agreed_actions_item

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
