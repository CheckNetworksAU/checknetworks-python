from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_trunk_plan_change_event_data_previous_type_type_1 import check_webhook_trunk_plan_change_event_data_previous_type_type_1
from ..models.webhook_trunk_plan_change_event_data_previous_type_type_1 import WebhookTrunkPlanChangeEventDataPreviousTypeType1
from ..models.webhook_trunk_plan_change_event_data_previous_type_type_2_type_1 import check_webhook_trunk_plan_change_event_data_previous_type_type_2_type_1
from ..models.webhook_trunk_plan_change_event_data_previous_type_type_2_type_1 import WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1
from ..models.webhook_trunk_plan_change_event_data_previous_type_type_3_type_1 import check_webhook_trunk_plan_change_event_data_previous_type_type_3_type_1
from ..models.webhook_trunk_plan_change_event_data_previous_type_type_3_type_1 import WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1
from ..models.webhook_trunk_plan_change_event_data_service_type import check_webhook_trunk_plan_change_event_data_service_type
from ..models.webhook_trunk_plan_change_event_data_service_type import WebhookTrunkPlanChangeEventDataServiceType
from ..models.webhook_trunk_plan_change_event_data_type import check_webhook_trunk_plan_change_event_data_type
from ..models.webhook_trunk_plan_change_event_data_type import WebhookTrunkPlanChangeEventDataType
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookTrunkPlanChangeEventData")



@_attrs_define
class WebhookTrunkPlanChangeEventData:
    """ 
        Attributes:
            service_type (WebhookTrunkPlanChangeEventDataServiceType):
            service_id (str): The trunk's `sipUsername`, or its `id` when it has no SIP credential. Example: 784512.
            trunk_id (UUID): The trunk's `id`.
            previous_type (None | WebhookTrunkPlanChangeEventDataPreviousTypeType1 |
                WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1 | WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1):
                The plan the trunk was on when the change was booked.
            previous_channels (int): The channels billed before the change; 0 on `payg`.
            type_ (WebhookTrunkPlanChangeEventDataType): The plan the change moves the trunk to.
            channels (int): The channels billed after the change; 0 on `payg`.
            effective_on (datetime.date): When the change takes effect. For a booked change it is the start of the next
                billing cycle. For an upgrade that applied at once it is today.
     """

    service_type: WebhookTrunkPlanChangeEventDataServiceType
    service_id: str
    trunk_id: UUID
    previous_type: None | WebhookTrunkPlanChangeEventDataPreviousTypeType1 | WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1 | WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1
    previous_channels: int
    type_: WebhookTrunkPlanChangeEventDataType
    channels: int
    effective_on: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_id = self.service_id

        trunk_id = str(self.trunk_id)

        previous_type: None | str
        if isinstance(self.previous_type, str):
            previous_type = self.previous_type
        elif isinstance(self.previous_type, str):
            previous_type = self.previous_type
        elif isinstance(self.previous_type, str):
            previous_type = self.previous_type
        else:
            previous_type = self.previous_type

        previous_channels = self.previous_channels

        type_: str = self.type_

        channels = self.channels

        effective_on = self.effective_on.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "trunkId": trunk_id,
            "previousType": previous_type,
            "previousChannels": previous_channels,
            "type": type_,
            "channels": channels,
            "effectiveOn": effective_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_type = check_webhook_trunk_plan_change_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        trunk_id = UUID(d.pop("trunkId"))




        def _parse_previous_type(data: object) -> None | WebhookTrunkPlanChangeEventDataPreviousTypeType1 | WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1 | WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_type_type_1 = check_webhook_trunk_plan_change_event_data_previous_type_type_1(data)



                return previous_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_type_type_2_type_1 = check_webhook_trunk_plan_change_event_data_previous_type_type_2_type_1(data)



                return previous_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_type_type_3_type_1 = check_webhook_trunk_plan_change_event_data_previous_type_type_3_type_1(data)



                return previous_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookTrunkPlanChangeEventDataPreviousTypeType1 | WebhookTrunkPlanChangeEventDataPreviousTypeType2Type1 | WebhookTrunkPlanChangeEventDataPreviousTypeType3Type1, data)

        previous_type = _parse_previous_type(d.pop("previousType"))


        previous_channels = d.pop("previousChannels")

        type_ = check_webhook_trunk_plan_change_event_data_type(d.pop("type"))




        channels = d.pop("channels")

        effective_on = datetime.date.fromisoformat(d.pop("effectiveOn"))




        webhook_trunk_plan_change_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            trunk_id=trunk_id,
            previous_type=previous_type,
            previous_channels=previous_channels,
            type_=type_,
            channels=channels,
            effective_on=effective_on,
        )


        webhook_trunk_plan_change_event_data.additional_properties = d
        return webhook_trunk_plan_change_event_data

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
