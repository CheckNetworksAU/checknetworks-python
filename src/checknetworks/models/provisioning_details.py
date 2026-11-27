from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.provisioning_details_protocol import check_provisioning_details_protocol
from ..models.provisioning_details_protocol import ProvisioningDetailsProtocol
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.authentication import Authentication
  from ..models.ip_address import IPAddress
  from ..models.provisioning_layer_2_details import ProvisioningLayer2Details
  from ..models.time_period import TimePeriod





T = TypeVar("T", bound="ProvisioningDetails")



@_attrs_define
class ProvisioningDetails:
    """ 
        Attributes:
            protocol (ProvisioningDetailsProtocol | Unset): Authentication Protocol Example: IPoE.
            point_of_presence (str | Unset): The Point of Presence the service connects to
            ip_address (IPAddress | Unset):
            speed_plan (str | Unset): The active Speed Plan for the service
            authentication (Authentication | Unset):
            request_date_time (str | Unset): Date and time that the provisioning request was received
            provision_date_time (str | Unset): Date and time that the provisioning request was processed
            last_update_date_time (str | Unset): Date and time that the provisioning request was last updated
            provision_period (TimePeriod | Unset):
            layer2 (ProvisioningLayer2Details | Unset):
     """

    protocol: ProvisioningDetailsProtocol | Unset = UNSET
    point_of_presence: str | Unset = UNSET
    ip_address: IPAddress | Unset = UNSET
    speed_plan: str | Unset = UNSET
    authentication: Authentication | Unset = UNSET
    request_date_time: str | Unset = UNSET
    provision_date_time: str | Unset = UNSET
    last_update_date_time: str | Unset = UNSET
    provision_period: TimePeriod | Unset = UNSET
    layer2: ProvisioningLayer2Details | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.authentication import Authentication # noqa: PLC0415
        from ..models.ip_address import IPAddress # noqa: PLC0415
        from ..models.provisioning_layer_2_details import ProvisioningLayer2Details # noqa: PLC0415
        from ..models.time_period import TimePeriod # noqa: PLC0415
        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol


        point_of_presence = self.point_of_presence

        ip_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ip_address, Unset):
            ip_address = self.ip_address.to_dict()

        speed_plan = self.speed_plan

        authentication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authentication, Unset):
            authentication = self.authentication.to_dict()

        request_date_time = self.request_date_time

        provision_date_time = self.provision_date_time

        last_update_date_time = self.last_update_date_time

        provision_period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provision_period, Unset):
            provision_period = self.provision_period.to_dict()

        layer2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.layer2, Unset):
            layer2 = self.layer2.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if point_of_presence is not UNSET:
            field_dict["pointOfPresence"] = point_of_presence
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if speed_plan is not UNSET:
            field_dict["speedPlan"] = speed_plan
        if authentication is not UNSET:
            field_dict["authentication"] = authentication
        if request_date_time is not UNSET:
            field_dict["requestDateTime"] = request_date_time
        if provision_date_time is not UNSET:
            field_dict["provisionDateTime"] = provision_date_time
        if last_update_date_time is not UNSET:
            field_dict["lastUpdateDateTime"] = last_update_date_time
        if provision_period is not UNSET:
            field_dict["provisionPeriod"] = provision_period
        if layer2 is not UNSET:
            field_dict["layer2"] = layer2

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authentication import Authentication # noqa: PLC0415
        from ..models.ip_address import IPAddress # noqa: PLC0415
        from ..models.provisioning_layer_2_details import ProvisioningLayer2Details # noqa: PLC0415
        from ..models.time_period import TimePeriod # noqa: PLC0415
        d = dict(src_dict)
        _protocol = d.pop("protocol", UNSET)
        protocol: ProvisioningDetailsProtocol | Unset
        if isinstance(_protocol,  Unset):
            protocol = UNSET
        else:
            protocol = check_provisioning_details_protocol(_protocol)




        point_of_presence = d.pop("pointOfPresence", UNSET)

        _ip_address = d.pop("ipAddress", UNSET)
        ip_address: IPAddress | Unset
        if isinstance(_ip_address,  Unset):
            ip_address = UNSET
        else:
            ip_address = IPAddress.from_dict(_ip_address)




        speed_plan = d.pop("speedPlan", UNSET)

        _authentication = d.pop("authentication", UNSET)
        authentication: Authentication | Unset
        if isinstance(_authentication,  Unset):
            authentication = UNSET
        else:
            authentication = Authentication.from_dict(_authentication)




        request_date_time = d.pop("requestDateTime", UNSET)

        provision_date_time = d.pop("provisionDateTime", UNSET)

        last_update_date_time = d.pop("lastUpdateDateTime", UNSET)

        _provision_period = d.pop("provisionPeriod", UNSET)
        provision_period: TimePeriod | Unset
        if isinstance(_provision_period,  Unset):
            provision_period = UNSET
        else:
            provision_period = TimePeriod.from_dict(_provision_period)




        _layer2 = d.pop("layer2", UNSET)
        layer2: ProvisioningLayer2Details | Unset
        if isinstance(_layer2,  Unset):
            layer2 = UNSET
        else:
            layer2 = ProvisioningLayer2Details.from_dict(_layer2)




        provisioning_details = cls(
            protocol=protocol,
            point_of_presence=point_of_presence,
            ip_address=ip_address,
            speed_plan=speed_plan,
            authentication=authentication,
            request_date_time=request_date_time,
            provision_date_time=provision_date_time,
            last_update_date_time=last_update_date_time,
            provision_period=provision_period,
            layer2=layer2,
        )


        provisioning_details.additional_properties = d
        return provisioning_details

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
