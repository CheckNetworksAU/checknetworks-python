from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.audit_log_entry_actor_type import AuditLogEntryActorType
from ..models.audit_log_entry_actor_type import check_audit_log_entry_actor_type
from typing import cast






T = TypeVar("T", bound="AuditLogEntryActor")



@_attrs_define
class AuditLogEntryActor:
    """ Who did it.

        Attributes:
            type_ (AuditLogEntryActorType): `user` is one of your portal users. `apiKey` is one of your API keys. `support`
                is our support staff acting on your behalf, signed in as one of your users. We never name the staff member.
            id (None | str): For a `user`, their id as `GET /account/users` names it. For an `apiKey`, the key's id, which
                is its `client_id`. `null` for `support`.
            name (str): The user's name, the key's name as it is now, or `Support`. Example: Billing sync.
            email (None | str): A user's email address. `null` for any other actor.
     """

    type_: AuditLogEntryActorType
    id: None | str
    name: str
    email: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id: None | str
        id = self.id

        name = self.name

        email: None | str
        email = self.email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "id": id,
            "name": name,
            "email": email,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_audit_log_entry_actor_type(d.pop("type"))




        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        name = d.pop("name")

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        audit_log_entry_actor = cls(
            type_=type_,
            id=id,
            name=name,
            email=email,
        )


        audit_log_entry_actor.additional_properties = d
        return audit_log_entry_actor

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
