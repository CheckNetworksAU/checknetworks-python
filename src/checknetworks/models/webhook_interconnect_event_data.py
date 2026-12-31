from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_interconnect_event_data_port_state import check_webhook_interconnect_event_data_port_state
from ..models.webhook_interconnect_event_data_port_state import WebhookInterconnectEventDataPortState
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookInterconnectEventData")



@_attrs_define
class WebhookInterconnectEventData:
    """ 
        Attributes:
            interconnect_id (UUID): The interconnect, as `GET /data/interconnects/{interconnectId}` reads it. Watch it by
                this id with `POST /watch`.
            name (str): The interconnect as the portal names it: the name we gave it, such as "BNE-IC-01", or "Interconnect"
                and the first eight characters of its id when it has none. Example: Interconnect 5d2a9c4e.
            port_state (WebhookInterconnectEventDataPortState): The port's state now: `down` on `interconnect.down`, `up` on
                `interconnect.up`. The same value as `portState` on the interconnect.
            live_handoff_services (int): How many live layer 2 handoff services are on the port. A suspended service is not
                counted.
            occurred_at (datetime.datetime): When our switch reading showed the change. We read the port every minute.
     """

    interconnect_id: UUID
    name: str
    port_state: WebhookInterconnectEventDataPortState
    live_handoff_services: int
    occurred_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        interconnect_id = str(self.interconnect_id)

        name = self.name

        port_state: str = self.port_state

        live_handoff_services = self.live_handoff_services

        occurred_at = self.occurred_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "interconnectId": interconnect_id,
            "name": name,
            "portState": port_state,
            "liveHandoffServices": live_handoff_services,
            "occurredAt": occurred_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        interconnect_id = UUID(d.pop("interconnectId"))




        name = d.pop("name")

        port_state = check_webhook_interconnect_event_data_port_state(d.pop("portState"))




        live_handoff_services = d.pop("liveHandoffServices")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        webhook_interconnect_event_data = cls(
            interconnect_id=interconnect_id,
            name=name,
            port_state=port_state,
            live_handoff_services=live_handoff_services,
            occurred_at=occurred_at,
        )


        webhook_interconnect_event_data.additional_properties = d
        return webhook_interconnect_event_data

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
