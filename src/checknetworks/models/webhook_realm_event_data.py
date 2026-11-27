from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_realm_event_data_status import check_webhook_realm_event_data_status
from ..models.webhook_realm_event_data_status import WebhookRealmEventDataStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookRealmEventData")



@_attrs_define
class WebhookRealmEventData:
    """ 
        Attributes:
            realm (str | Unset):  Example: example.net.au.
            status (WebhookRealmEventDataStatus | Unset):
            reason (str | Unset): Why the realm was not granted. On `data.realm.rejected` only.
            decided_at (datetime.datetime | Unset):
     """

    realm: str | Unset = UNSET
    status: WebhookRealmEventDataStatus | Unset = UNSET
    reason: str | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        realm = self.realm

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        reason = self.reason

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if realm is not UNSET:
            field_dict["realm"] = realm
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        realm = d.pop("realm", UNSET)

        _status = d.pop("status", UNSET)
        status: WebhookRealmEventDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_realm_event_data_status(_status)




        reason = d.pop("reason", UNSET)

        _decided_at = d.pop("decidedAt", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at,  Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)




        webhook_realm_event_data = cls(
            realm=realm,
            status=status,
            reason=reason,
            decided_at=decided_at,
        )


        webhook_realm_event_data.additional_properties = d
        return webhook_realm_event_data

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
