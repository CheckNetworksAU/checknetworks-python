from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookVoiceEmergencyCallEventDataEmergencyAddressType0")



@_attrs_define
class WebhookVoiceEmergencyCallEventDataEmergencyAddressType0:
    """ The emergency address on file for `callerNumber`: what the emergency service is told. Null when the number calling
    is not one of the service's numbers, or has no address. Check it is right.

        Attributes:
            id (UUID): The address's id, as on `GET /emergency-addresses/{id}`.
            label (None | str):
            address (str): The service address on one line.
            locality (None | str):
            state (None | str):
            postcode (None | str):
     """

    id: UUID
    label: None | str
    address: str
    locality: None | str
    state: None | str
    postcode: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        label: None | str
        label = self.label

        address = self.address

        locality: None | str
        locality = self.locality

        state: None | str
        state = self.state

        postcode: None | str
        postcode = self.postcode


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "label": label,
            "address": address,
            "locality": locality,
            "state": state,
            "postcode": postcode,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        address = d.pop("address")

        def _parse_locality(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        locality = _parse_locality(d.pop("locality"))


        def _parse_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state = _parse_state(d.pop("state"))


        def _parse_postcode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        postcode = _parse_postcode(d.pop("postcode"))


        webhook_voice_emergency_call_event_data_emergency_address_type_0 = cls(
            id=id,
            label=label,
            address=address,
            locality=locality,
            state=state,
            postcode=postcode,
        )


        webhook_voice_emergency_call_event_data_emergency_address_type_0.additional_properties = d
        return webhook_voice_emergency_call_event_data_emergency_address_type_0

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
