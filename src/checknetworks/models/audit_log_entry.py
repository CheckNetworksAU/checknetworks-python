from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.audit_log_entry_actor import AuditLogEntryActor
  from ..models.audit_log_entry_changes import AuditLogEntryChanges
  from ..models.audit_log_entry_context import AuditLogEntryContext
  from ..models.audit_log_entry_target_type_0 import AuditLogEntryTargetType0





T = TypeVar("T", bound="AuditLogEntry")



@_attrs_define
class AuditLogEntry:
    """ One entry in your account's audit trail: something one of your portal
    users, one of your API keys or our support staff did on your account. The
    same entries your portal's Audit Log page shows. Entries are never changed
    or removed.

        Attributes:
            id (UUID): The entry's id. Opaque.
            action (str): What was done, as a key. New keys are added as the platform grows. Example: user.login.
            action_label (str): The action in words, as the portal shows it. The wording can change. Example: Signed In.
            actor (AuditLogEntryActor): Who did it.
            target (AuditLogEntryTargetType0 | None): What it was done to, when the entry names one. `ref` is its public id
                where it has one. That is an end user's number, a trunk's or user's id, an invoice's id or a ticket's reference.
                Otherwise `ref` is `null`.
            ip (None | str): The address the action came from. `null` when our support staff did it or when none was
                recorded.
            changes (AuditLogEntryChanges): What changed, by field. Each value has a `from` and a `to`, as text. Either is
                `—` where a value was not set. Empty when the entry records no change.
            context (AuditLogEntryContext): Further detail, by label, as text. Internal identifiers are never included.
                Empty when there is none.
            created_at (datetime.datetime): When it happened, in UTC.
     """

    id: UUID
    action: str
    action_label: str
    actor: AuditLogEntryActor
    target: AuditLogEntryTargetType0 | None
    ip: None | str
    changes: AuditLogEntryChanges
    context: AuditLogEntryContext
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.audit_log_entry_actor import AuditLogEntryActor # noqa: PLC0415
        from ..models.audit_log_entry_changes import AuditLogEntryChanges # noqa: PLC0415
        from ..models.audit_log_entry_context import AuditLogEntryContext # noqa: PLC0415
        from ..models.audit_log_entry_target_type_0 import AuditLogEntryTargetType0 # noqa: PLC0415
        id = str(self.id)

        action = self.action

        action_label = self.action_label

        actor = self.actor.to_dict()

        target: dict[str, Any] | None
        if isinstance(self.target, AuditLogEntryTargetType0):
            target = self.target.to_dict()
        else:
            target = self.target

        ip: None | str
        ip = self.ip

        changes = self.changes.to_dict()

        context = self.context.to_dict()

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "action": action,
            "actionLabel": action_label,
            "actor": actor,
            "target": target,
            "ip": ip,
            "changes": changes,
            "context": context,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_log_entry_actor import AuditLogEntryActor # noqa: PLC0415
        from ..models.audit_log_entry_changes import AuditLogEntryChanges # noqa: PLC0415
        from ..models.audit_log_entry_context import AuditLogEntryContext # noqa: PLC0415
        from ..models.audit_log_entry_target_type_0 import AuditLogEntryTargetType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        action = d.pop("action")

        action_label = d.pop("actionLabel")

        actor = AuditLogEntryActor.from_dict(d.pop("actor"))




        def _parse_target(data: object) -> AuditLogEntryTargetType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_type_0 = AuditLogEntryTargetType0.from_dict(data)



                return target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuditLogEntryTargetType0 | None, data)

        target = _parse_target(d.pop("target"))


        def _parse_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ip = _parse_ip(d.pop("ip"))


        changes = AuditLogEntryChanges.from_dict(d.pop("changes"))




        context = AuditLogEntryContext.from_dict(d.pop("context"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        audit_log_entry = cls(
            id=id,
            action=action,
            action_label=action_label,
            actor=actor,
            target=target,
            ip=ip,
            changes=changes,
            context=context,
            created_at=created_at,
        )


        audit_log_entry.additional_properties = d
        return audit_log_entry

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
