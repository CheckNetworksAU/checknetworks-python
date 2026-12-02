from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.service_usage_call_direction import ServiceUsageCallDirection





T = TypeVar("T", bound="ServiceUsageCallsType0")



@_attrs_define
class ServiceUsageCallsType0:
    """ The calls our invoice charges for: answered calls you made with a price above $0, and answered calls to your inbound
    numbers where we charge for them. Calls a plan includes are counted at $0, as the invoice lists them. Null for a
    service that carries no calls.

        Attributes:
            count (int):
            seconds (int): The calls' lengths added up, as each call record gives it.
            minutes (float): `seconds` in minutes, to one decimal place. Example: 152.5.
            charge_ex_gst (str):  Example: 18.42.
            outbound (ServiceUsageCallDirection): The calls in one direction. Each direction bills on its own invoice lines.
            inbound (ServiceUsageCallDirection): The calls in one direction. Each direction bills on its own invoice lines.
     """

    count: int
    seconds: int
    minutes: float
    charge_ex_gst: str
    outbound: ServiceUsageCallDirection
    inbound: ServiceUsageCallDirection
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_usage_call_direction import ServiceUsageCallDirection # noqa: PLC0415
        count = self.count

        seconds = self.seconds

        minutes = self.minutes

        charge_ex_gst = self.charge_ex_gst

        outbound = self.outbound.to_dict()

        inbound = self.inbound.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "count": count,
            "seconds": seconds,
            "minutes": minutes,
            "chargeExGst": charge_ex_gst,
            "outbound": outbound,
            "inbound": inbound,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_usage_call_direction import ServiceUsageCallDirection # noqa: PLC0415
        d = dict(src_dict)
        count = d.pop("count")

        seconds = d.pop("seconds")

        minutes = d.pop("minutes")

        charge_ex_gst = d.pop("chargeExGst")

        outbound = ServiceUsageCallDirection.from_dict(d.pop("outbound"))




        inbound = ServiceUsageCallDirection.from_dict(d.pop("inbound"))




        service_usage_calls_type_0 = cls(
            count=count,
            seconds=seconds,
            minutes=minutes,
            charge_ex_gst=charge_ex_gst,
            outbound=outbound,
            inbound=inbound,
        )


        service_usage_calls_type_0.additional_properties = d
        return service_usage_calls_type_0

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
