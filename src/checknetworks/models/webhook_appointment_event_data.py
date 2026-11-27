from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_appointment_event_data_network import check_webhook_appointment_event_data_network
from ..models.webhook_appointment_event_data_network import WebhookAppointmentEventDataNetwork
from ..models.webhook_appointment_event_data_status import check_webhook_appointment_event_data_status
from ..models.webhook_appointment_event_data_status import WebhookAppointmentEventDataStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="WebhookAppointmentEventData")



@_attrs_define
class WebhookAppointmentEventData:
    """ 
        Attributes:
            appointment_id (str | Unset): The carrier's appointment reference, matching the appointment endpoints. Example:
                APT000012345678.
            network (WebhookAppointmentEventDataNetwork | Unset):
            status (WebhookAppointmentEventDataStatus | Unset): The appointment's status in the words the appointment
                endpoints publish, never the carrier's raw string.
            previous_status (None | str | Unset): What it was immediately before this change.
            slot_start (None | str | Unset): The appointment window, relayed as the carrier's own ISO-8601 string with its
                offset intact — the time your end user was told, not a normalised UTC rendering of it.
            slot_end (None | str | Unset):
            previous_slot_start (None | str | Unset): The window this appointment used to hold. Present on
                `appointment.rescheduled` only, so you can find the booking in your own calendar rather than guessing which one
                moved.
            previous_slot_end (None | str | Unset):
            order_id (None | str | Unset): The order the appointment belongs to, in the same reference `/data/orders`
                publishes. Null for an appointment not yet attached to an order.
            location_id (None | str | Unset): The carrier's location identifier for the premises.
     """

    appointment_id: str | Unset = UNSET
    network: WebhookAppointmentEventDataNetwork | Unset = UNSET
    status: WebhookAppointmentEventDataStatus | Unset = UNSET
    previous_status: None | str | Unset = UNSET
    slot_start: None | str | Unset = UNSET
    slot_end: None | str | Unset = UNSET
    previous_slot_start: None | str | Unset = UNSET
    previous_slot_end: None | str | Unset = UNSET
    order_id: None | str | Unset = UNSET
    location_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        appointment_id = self.appointment_id

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        previous_status: None | str | Unset
        if isinstance(self.previous_status, Unset):
            previous_status = UNSET
        else:
            previous_status = self.previous_status

        slot_start: None | str | Unset
        if isinstance(self.slot_start, Unset):
            slot_start = UNSET
        else:
            slot_start = self.slot_start

        slot_end: None | str | Unset
        if isinstance(self.slot_end, Unset):
            slot_end = UNSET
        else:
            slot_end = self.slot_end

        previous_slot_start: None | str | Unset
        if isinstance(self.previous_slot_start, Unset):
            previous_slot_start = UNSET
        else:
            previous_slot_start = self.previous_slot_start

        previous_slot_end: None | str | Unset
        if isinstance(self.previous_slot_end, Unset):
            previous_slot_end = UNSET
        else:
            previous_slot_end = self.previous_slot_end

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if network is not UNSET:
            field_dict["network"] = network
        if status is not UNSET:
            field_dict["status"] = status
        if previous_status is not UNSET:
            field_dict["previousStatus"] = previous_status
        if slot_start is not UNSET:
            field_dict["slotStart"] = slot_start
        if slot_end is not UNSET:
            field_dict["slotEnd"] = slot_end
        if previous_slot_start is not UNSET:
            field_dict["previousSlotStart"] = previous_slot_start
        if previous_slot_end is not UNSET:
            field_dict["previousSlotEnd"] = previous_slot_end
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if location_id is not UNSET:
            field_dict["locationId"] = location_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appointment_id = d.pop("appointmentId", UNSET)

        _network = d.pop("network", UNSET)
        network: WebhookAppointmentEventDataNetwork | Unset
        if isinstance(_network,  Unset):
            network = UNSET
        else:
            network = check_webhook_appointment_event_data_network(_network)




        _status = d.pop("status", UNSET)
        status: WebhookAppointmentEventDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_appointment_event_data_status(_status)




        def _parse_previous_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_status = _parse_previous_status(d.pop("previousStatus", UNSET))


        def _parse_slot_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slot_start = _parse_slot_start(d.pop("slotStart", UNSET))


        def _parse_slot_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slot_end = _parse_slot_end(d.pop("slotEnd", UNSET))


        def _parse_previous_slot_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_slot_start = _parse_previous_slot_start(d.pop("previousSlotStart", UNSET))


        def _parse_previous_slot_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_slot_end = _parse_previous_slot_end(d.pop("previousSlotEnd", UNSET))


        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("locationId", UNSET))


        webhook_appointment_event_data = cls(
            appointment_id=appointment_id,
            network=network,
            status=status,
            previous_status=previous_status,
            slot_start=slot_start,
            slot_end=slot_end,
            previous_slot_start=previous_slot_start,
            previous_slot_end=previous_slot_end,
            order_id=order_id,
            location_id=location_id,
        )


        webhook_appointment_event_data.additional_properties = d
        return webhook_appointment_event_data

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
