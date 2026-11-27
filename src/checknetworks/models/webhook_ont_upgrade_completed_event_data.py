from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_ont_upgrade_completed_event_data_service_type import check_webhook_ont_upgrade_completed_event_data_service_type
from ..models.webhook_ont_upgrade_completed_event_data_service_type import WebhookOntUpgradeCompletedEventDataServiceType
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookOntUpgradeCompletedEventData")



@_attrs_define
class WebhookOntUpgradeCompletedEventData:
    """ 
        Attributes:
            service_type (WebhookOntUpgradeCompletedEventDataServiceType):
            service_id (None | str): The service id used by the data endpoints. Example: OAC000000123456.
            succeeded (bool): Whether the ONT was upgraded. False when the carrier closed the upgrade without doing it; the
                service is unchanged.
            target_sku (None | str): The speed asked for with the upgrade, by its SKU, or null when none was recorded.
                Example: Opt-WSL3-500-50.
            target_speed (None | str): The same speed, by its name. Example: Opticomm Home 500/50.
            speed_change_submitted (bool): Whether the change to the target speed was submitted after the upgrade. Always
                false when `succeeded` is false. When the upgrade succeeded but this is false, the change could not be sent yet
                (most often the site does not offer the speed yet): our staff are told and follow it up, and the service stays
                on its current speed.
            completed_at (datetime.datetime): When we recorded the outcome.
     """

    service_type: WebhookOntUpgradeCompletedEventDataServiceType
    service_id: None | str
    succeeded: bool
    target_sku: None | str
    target_speed: None | str
    speed_change_submitted: bool
    completed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id

        succeeded = self.succeeded

        target_sku: None | str
        target_sku = self.target_sku

        target_speed: None | str
        target_speed = self.target_speed

        speed_change_submitted = self.speed_change_submitted

        completed_at = self.completed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "succeeded": succeeded,
            "targetSku": target_sku,
            "targetSpeed": target_speed,
            "speedChangeSubmitted": speed_change_submitted,
            "completedAt": completed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_type = check_webhook_ont_upgrade_completed_event_data_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        succeeded = d.pop("succeeded")

        def _parse_target_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_sku = _parse_target_sku(d.pop("targetSku"))


        def _parse_target_speed(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_speed = _parse_target_speed(d.pop("targetSpeed"))


        speed_change_submitted = d.pop("speedChangeSubmitted")

        completed_at = datetime.datetime.fromisoformat(d.pop("completedAt"))




        webhook_ont_upgrade_completed_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            succeeded=succeeded,
            target_sku=target_sku,
            target_speed=target_speed,
            speed_change_submitted=speed_change_submitted,
            completed_at=completed_at,
        )


        webhook_ont_upgrade_completed_event_data.additional_properties = d
        return webhook_ont_upgrade_completed_event_data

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
