from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ServiceUsageSmsType0")



@_attrs_define
class ServiceUsageSmsType0:
    """ The SMS sent from this number or sender ID, as billed: those that reached the network, not one of our own notices to
    you. Null for a service that carries no SMS.

        Attributes:
            messages (int): Messages sent.
            segments (int): The parts the sent messages took. A long message is sent, and priced, as several.
            received (int): Messages received on the number. We do not charge for them.
            charge_ex_gst (str): The sent messages' charges added up. SMS is billed as one line for your whole account,
                rounded up to the cent once, so the numbers' charges can add up to a cent or so more than that line. Example:
                4.80.
     """

    messages: int
    segments: int
    received: int
    charge_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        messages = self.messages

        segments = self.segments

        received = self.received

        charge_ex_gst = self.charge_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "messages": messages,
            "segments": segments,
            "received": received,
            "chargeExGst": charge_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        messages = d.pop("messages")

        segments = d.pop("segments")

        received = d.pop("received")

        charge_ex_gst = d.pop("chargeExGst")

        service_usage_sms_type_0 = cls(
            messages=messages,
            segments=segments,
            received=received,
            charge_ex_gst=charge_ex_gst,
        )


        service_usage_sms_type_0.additional_properties = d
        return service_usage_sms_type_0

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
