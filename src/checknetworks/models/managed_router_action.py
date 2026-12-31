from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.managed_router_action_action import check_managed_router_action_action
from ..models.managed_router_action_action import ManagedRouterActionAction
from ..models.managed_router_action_status import check_managed_router_action_status
from ..models.managed_router_action_status import ManagedRouterActionStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ManagedRouterAction")



@_attrs_define
class ManagedRouterAction:
    """ Something asked of a managed router, and how it went.

        Attributes:
            id (UUID):  Example: 7b1f0c52-3a8e-4d67-9f21-6c4e8d2a5b90.
            action (ManagedRouterActionAction): `settings` is a change to its Wi-Fi, or to your template for its model.
                Example: reboot.
            status (ManagedRouterActionStatus): `queued` until the router takes it. That is usually within a minute, and
                when it next reports if it is off. `cancelled` means the router stopped being managed first. Example: queued.
            firmware_version (None | str): The version it is updating to. Null on any other action.
            error (None | str): Why it failed. Null otherwise.
            requested_at (datetime.datetime):
            finished_at (datetime.datetime | None):
     """

    id: UUID
    action: ManagedRouterActionAction
    status: ManagedRouterActionStatus
    firmware_version: None | str
    error: None | str
    requested_at: datetime.datetime
    finished_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        action: str = self.action

        status: str = self.status

        firmware_version: None | str
        firmware_version = self.firmware_version

        error: None | str
        error = self.error

        requested_at = self.requested_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "action": action,
            "status": status,
            "firmwareVersion": firmware_version,
            "error": error,
            "requestedAt": requested_at,
            "finishedAt": finished_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        action = check_managed_router_action_action(d.pop("action"))




        status = check_managed_router_action_status(d.pop("status"))




        def _parse_firmware_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        firmware_version = _parse_firmware_version(d.pop("firmwareVersion"))


        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))


        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finishedAt"))


        managed_router_action = cls(
            id=id,
            action=action,
            status=status,
            firmware_version=firmware_version,
            error=error,
            requested_at=requested_at,
            finished_at=finished_at,
        )


        managed_router_action.additional_properties = d
        return managed_router_action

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
