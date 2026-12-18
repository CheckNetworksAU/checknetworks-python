from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_order_action_required_type_0_reason import check_data_order_action_required_type_0_reason
from ..models.data_order_action_required_type_0_reason import DataOrderActionRequiredType0Reason
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DataOrderActionRequiredType0")



@_attrs_define
class DataOrderActionRequiredType0:
    """ What an order waiting for you needs, or null. Nothing has been sent to the carrier. Answer an appointment or port
    with `PATCH /data/orders/{orderId}`, and a provisioning request with the provisioning call for the order.

        Attributes:
            reason (DataOrderActionRequiredType0Reason): "provisioningRequired" means the order has no provisioning request
                yet. Send it with `POST /data/provisioning/ipoe`, `pppoe` or `layer2`, naming the order. That call places the
                order with the carrier. "appointmentRequired" means a technician is needed. Attach an appointment. "ntdFull"
                means every port on the NTD is in use. Attach an appointment for a new NTD, or name a port to take over.
            timeslots_href (str): The order's timeslots read.
            expires_at (datetime.datetime): When the order is cancelled if it is still waiting.
            demand_type (None | str | Unset): The appointment type a technician visit for this order needs. Example:
                Standard Install.
     """

    reason: DataOrderActionRequiredType0Reason
    timeslots_href: str
    expires_at: datetime.datetime
    demand_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        timeslots_href = self.timeslots_href

        expires_at = self.expires_at.isoformat()

        demand_type: None | str | Unset
        if isinstance(self.demand_type, Unset):
            demand_type = UNSET
        else:
            demand_type = self.demand_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "timeslotsHref": timeslots_href,
            "expiresAt": expires_at,
        })
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = check_data_order_action_required_type_0_reason(d.pop("reason"))




        timeslots_href = d.pop("timeslotsHref")

        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        def _parse_demand_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        demand_type = _parse_demand_type(d.pop("demandType", UNSET))


        data_order_action_required_type_0 = cls(
            reason=reason,
            timeslots_href=timeslots_href,
            expires_at=expires_at,
            demand_type=demand_type,
        )


        data_order_action_required_type_0.additional_properties = d
        return data_order_action_required_type_0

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
