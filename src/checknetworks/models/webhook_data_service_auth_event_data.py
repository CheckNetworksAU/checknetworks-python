from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_data_service_auth_event_data_network import check_webhook_data_service_auth_event_data_network
from ..models.webhook_data_service_auth_event_data_network import WebhookDataServiceAuthEventDataNetwork
from ..models.webhook_data_service_auth_event_data_service_type import check_webhook_data_service_auth_event_data_service_type
from ..models.webhook_data_service_auth_event_data_service_type import WebhookDataServiceAuthEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookDataServiceAuthEventData")



@_attrs_define
class WebhookDataServiceAuthEventData:
    """ 
        Attributes:
            service_type (WebhookDataServiceAuthEventDataServiceType):
            service_id (None | str): The service's id (its AVC or OAC), as `GET /data/radius/{ref}` and `POST /watch` take
                it. Example: AVC000123456789.
            network (WebhookDataServiceAuthEventDataNetwork):
            reason (None | str | Unset): On `data.service.authFailing`: why the latest login was refused. `bad_credential`
                is a wrong username or password, `no_live_service` a service that is not active, and `wrong_line` a login used
                on a different line from its service's. Other codes may be added. Example: bad_credential.
            reason_text (str | Unset): On `data.service.authFailing`, the reason in words. Example: The username or password
                the router sent is wrong..
            first_seen_at (datetime.datetime | Unset): On `data.service.authFailing`, when we first saw the refusals.
            attempts (int | Unset): On `data.service.authFailing`, how many logins have been refused since `firstSeenAt`.
            failing_since (datetime.datetime | Unset): On `data.service.authRecovered`, when the refusals were first seen.
            recovered_at (datetime.datetime | Unset): On `data.service.authRecovered`, when the login was accepted.
     """

    service_type: WebhookDataServiceAuthEventDataServiceType
    service_id: None | str
    network: WebhookDataServiceAuthEventDataNetwork
    reason: None | str | Unset = UNSET
    reason_text: str | Unset = UNSET
    first_seen_at: datetime.datetime | Unset = UNSET
    attempts: int | Unset = UNSET
    failing_since: datetime.datetime | Unset = UNSET
    recovered_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id

        network: str = self.network

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        reason_text = self.reason_text

        first_seen_at: str | Unset = UNSET
        if not isinstance(self.first_seen_at, Unset):
            first_seen_at = self.first_seen_at.isoformat()

        attempts = self.attempts

        failing_since: str | Unset = UNSET
        if not isinstance(self.failing_since, Unset):
            failing_since = self.failing_since.isoformat()

        recovered_at: str | Unset = UNSET
        if not isinstance(self.recovered_at, Unset):
            recovered_at = self.recovered_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "network": network,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_text is not UNSET:
            field_dict["reasonText"] = reason_text
        if first_seen_at is not UNSET:
            field_dict["firstSeenAt"] = first_seen_at
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if failing_since is not UNSET:
            field_dict["failingSince"] = failing_since
        if recovered_at is not UNSET:
            field_dict["recoveredAt"] = recovered_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_type = check_webhook_data_service_auth_event_data_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        network = check_webhook_data_service_auth_event_data_network(d.pop("network"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        reason_text = d.pop("reasonText", UNSET)

        _first_seen_at = d.pop("firstSeenAt", UNSET)
        first_seen_at: datetime.datetime | Unset
        if isinstance(_first_seen_at,  Unset):
            first_seen_at = UNSET
        else:
            first_seen_at = datetime.datetime.fromisoformat(_first_seen_at)




        attempts = d.pop("attempts", UNSET)

        _failing_since = d.pop("failingSince", UNSET)
        failing_since: datetime.datetime | Unset
        if isinstance(_failing_since,  Unset):
            failing_since = UNSET
        else:
            failing_since = datetime.datetime.fromisoformat(_failing_since)




        _recovered_at = d.pop("recoveredAt", UNSET)
        recovered_at: datetime.datetime | Unset
        if isinstance(_recovered_at,  Unset):
            recovered_at = UNSET
        else:
            recovered_at = datetime.datetime.fromisoformat(_recovered_at)




        webhook_data_service_auth_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            network=network,
            reason=reason,
            reason_text=reason_text,
            first_seen_at=first_seen_at,
            attempts=attempts,
            failing_since=failing_since,
            recovered_at=recovered_at,
        )


        webhook_data_service_auth_event_data.additional_properties = d
        return webhook_data_service_auth_event_data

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
