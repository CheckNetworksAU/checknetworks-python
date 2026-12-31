from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_caller_id_event_data_status import check_webhook_caller_id_event_data_status
from ..models.webhook_caller_id_event_data_status import WebhookCallerIdEventDataStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookCallerIdEventData")



@_attrs_define
class WebhookCallerIdEventData:
    """ 
        Attributes:
            id (UUID): The request's public id, as `GET /caller-id-authorisations/{id}` takes it. Example:
                2e8b4c17-9f3a-4d60-8b1e-7c5a2f9d0e63.
            caller_id (str): The number asked for, E.164 digits without the `+`. Example: 61299990000.
            status (WebhookCallerIdEventDataStatus): `approved` means the number can now be set as a trunk's default caller
                ID. `rejected` means it cannot, and `reason` says why. `revoked` means an approval was withdrawn because your
                right to use the number could not be confirmed again: it can no longer be presented, and `reason` says why.
            reason (str | Unset): Why the request was refused or the approval revoked. On `rejected` and `revoked` only.
            decided_at (datetime.datetime | Unset):
     """

    id: UUID
    caller_id: str
    status: WebhookCallerIdEventDataStatus
    reason: str | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        caller_id = self.caller_id

        status: str = self.status

        reason = self.reason

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "callerId": caller_id,
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        caller_id = d.pop("callerId")

        status = check_webhook_caller_id_event_data_status(d.pop("status"))




        reason = d.pop("reason", UNSET)

        _decided_at = d.pop("decidedAt", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at,  Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)




        webhook_caller_id_event_data = cls(
            id=id,
            caller_id=caller_id,
            status=status,
            reason=reason,
            decided_at=decided_at,
        )


        webhook_caller_id_event_data.additional_properties = d
        return webhook_caller_id_event_data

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
