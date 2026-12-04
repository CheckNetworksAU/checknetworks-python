from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_offering_ports_item_port_speed_mbps import check_transit_offering_ports_item_port_speed_mbps
from ..models.transit_offering_ports_item_port_speed_mbps import TransitOfferingPortsItemPortSpeedMbps
from typing import cast






T = TypeVar("T", bound="TransitOfferingPortsItem")



@_attrs_define
class TransitOfferingPortsItem:
    """ 
        Attributes:
            port_speed_mbps (TransitOfferingPortsItemPortSpeedMbps):
            included (bool): True for the 10G port, which costs nothing more.
            needs_approval (bool): True when the port has no price for your account, so an order on it waits for us to
                approve it.
            monthly_ex_gst (None | str): The port's monthly price in dollars ex GST. `0.00` when included; null when it has
                no price. Example: 450.00.
            monthly_gst (None | str):  Example: 45.00.
            monthly_inc_gst (None | str):  Example: 495.00.
     """

    port_speed_mbps: TransitOfferingPortsItemPortSpeedMbps
    included: bool
    needs_approval: bool
    monthly_ex_gst: None | str
    monthly_gst: None | str
    monthly_inc_gst: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        port_speed_mbps: int = self.port_speed_mbps

        included = self.included

        needs_approval = self.needs_approval

        monthly_ex_gst: None | str
        monthly_ex_gst = self.monthly_ex_gst

        monthly_gst: None | str
        monthly_gst = self.monthly_gst

        monthly_inc_gst: None | str
        monthly_inc_gst = self.monthly_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portSpeedMbps": port_speed_mbps,
            "included": included,
            "needsApproval": needs_approval,
            "monthlyExGst": monthly_ex_gst,
            "monthlyGst": monthly_gst,
            "monthlyIncGst": monthly_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        port_speed_mbps = check_transit_offering_ports_item_port_speed_mbps(d.pop("portSpeedMbps"))




        included = d.pop("included")

        needs_approval = d.pop("needsApproval")

        def _parse_monthly_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_ex_gst = _parse_monthly_ex_gst(d.pop("monthlyExGst"))


        def _parse_monthly_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_gst = _parse_monthly_gst(d.pop("monthlyGst"))


        def _parse_monthly_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_inc_gst = _parse_monthly_inc_gst(d.pop("monthlyIncGst"))


        transit_offering_ports_item = cls(
            port_speed_mbps=port_speed_mbps,
            included=included,
            needs_approval=needs_approval,
            monthly_ex_gst=monthly_ex_gst,
            monthly_gst=monthly_gst,
            monthly_inc_gst=monthly_inc_gst,
        )


        transit_offering_ports_item.additional_properties = d
        return transit_offering_ports_item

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
