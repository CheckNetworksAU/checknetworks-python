from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.outage_subscription_channel import check_outage_subscription_channel
from ..models.outage_subscription_channel import OutageSubscriptionChannel
from ..models.outage_subscription_scope import check_outage_subscription_scope
from ..models.outage_subscription_scope import OutageSubscriptionScope
from ..models.outage_subscription_status import check_outage_subscription_status
from ..models.outage_subscription_status import OutageSubscriptionStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="OutageSubscription")



@_attrs_define
class OutageSubscription:
    """ An email address or Australian mobile subscribed to our outage notices for your account. It is `pending` until the
    person follows the link they are sent, and only then are notices sent to it.

        Attributes:
            id (UUID): The subscription's id, for `DELETE /outages/subscriptions/{id}`.
            channel (OutageSubscriptionChannel):
            address (str): The email address in lower case, or the mobile in E.164. Example: +61412345678.
            scope (OutageSubscriptionScope): Which outages it is told of.
            status (OutageSubscriptionStatus): `pending` until the person confirms by the link; `active` after.
            confirmed_at (datetime.datetime | None):
            created_at (datetime.datetime | None):
     """

    id: UUID
    channel: OutageSubscriptionChannel
    address: str
    scope: OutageSubscriptionScope
    status: OutageSubscriptionStatus
    confirmed_at: datetime.datetime | None
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel: str = self.channel

        address = self.address

        scope: str = self.scope

        status: str = self.status

        confirmed_at: None | str
        if isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "channel": channel,
            "address": address,
            "scope": scope,
            "status": status,
            "confirmedAt": confirmed_at,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        channel = check_outage_subscription_channel(d.pop("channel"))




        address = d.pop("address")

        scope = check_outage_subscription_scope(d.pop("scope"))




        status = check_outage_subscription_status(d.pop("status"))




        def _parse_confirmed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        outage_subscription = cls(
            id=id,
            channel=channel,
            address=address,
            scope=scope,
            status=status,
            confirmed_at=confirmed_at,
            created_at=created_at,
        )


        outage_subscription.additional_properties = d
        return outage_subscription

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
