from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_account_event_data_status import check_webhook_account_event_data_status
from ..models.webhook_account_event_data_status import WebhookAccountEventDataStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookAccountEventData")



@_attrs_define
class WebhookAccountEventData:
    """ 
        Attributes:
            account_id (str): Your account, as `clientNumber` on `GET /account`. Example: 840100.
            status (WebhookAccountEventDataStatus): Where the account ended up.
            reason (str | Unset): On `account.suspended`, the reason we gave you by email. It is one of a fixed set:
                `Invoices on the account are overdue.`, `We have seen activity on the account that we need to check.` or `We
                have seen messages or calls on the account that we need to check.` A hardship arrangement's agreed pause gives
                its own. Example: Invoices on the account are overdue..
            suspended_at (datetime.datetime | Unset): On `account.suspended`, when it was suspended.
            reinstated_at (datetime.datetime | Unset): On `account.reinstated`, when it was reinstated.
     """

    account_id: str
    status: WebhookAccountEventDataStatus
    reason: str | Unset = UNSET
    suspended_at: datetime.datetime | Unset = UNSET
    reinstated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        status: str = self.status

        reason = self.reason

        suspended_at: str | Unset = UNSET
        if not isinstance(self.suspended_at, Unset):
            suspended_at = self.suspended_at.isoformat()

        reinstated_at: str | Unset = UNSET
        if not isinstance(self.reinstated_at, Unset):
            reinstated_at = self.reinstated_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "accountId": account_id,
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if suspended_at is not UNSET:
            field_dict["suspendedAt"] = suspended_at
        if reinstated_at is not UNSET:
            field_dict["reinstatedAt"] = reinstated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("accountId")

        status = check_webhook_account_event_data_status(d.pop("status"))




        reason = d.pop("reason", UNSET)

        _suspended_at = d.pop("suspendedAt", UNSET)
        suspended_at: datetime.datetime | Unset
        if isinstance(_suspended_at,  Unset):
            suspended_at = UNSET
        else:
            suspended_at = datetime.datetime.fromisoformat(_suspended_at)




        _reinstated_at = d.pop("reinstatedAt", UNSET)
        reinstated_at: datetime.datetime | Unset
        if isinstance(_reinstated_at,  Unset):
            reinstated_at = UNSET
        else:
            reinstated_at = datetime.datetime.fromisoformat(_reinstated_at)




        webhook_account_event_data = cls(
            account_id=account_id,
            status=status,
            reason=reason,
            suspended_at=suspended_at,
            reinstated_at=reinstated_at,
        )


        webhook_account_event_data.additional_properties = d
        return webhook_account_event_data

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
