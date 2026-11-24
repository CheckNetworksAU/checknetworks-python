from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_health_report_ready_event_data_network import check_webhook_service_health_report_ready_event_data_network
from ..models.webhook_service_health_report_ready_event_data_network import WebhookServiceHealthReportReadyEventDataNetwork
from ..models.webhook_service_health_report_ready_event_data_service_type import check_webhook_service_health_report_ready_event_data_service_type
from ..models.webhook_service_health_report_ready_event_data_service_type import WebhookServiceHealthReportReadyEventDataServiceType
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookServiceHealthReportReadyEventData")



@_attrs_define
class WebhookServiceHealthReportReadyEventData:
    """ 
        Attributes:
            report_id (str): The report's reference (HRI #), as the health reads take it (`GET
                /nbn/service_health/report/{hrId}` or `GET /opticomm/service_health/{hrId}`). Example: HRI000000123456.
            service_type (WebhookServiceHealthReportReadyEventDataServiceType):
            service_id (None | str): The service id used by the data endpoints. Example: AVC000123456789.
            network (WebhookServiceHealthReportReadyEventDataNetwork): Which network's health endpoints read the report.
            overall (None | str): The report's overall condition as the carrier gives it, such as `Green`, `Amber` or `Red`;
                null when it gave none. Example: Green.
            ready_at (datetime.datetime): When the report was stored and became readable.
     """

    report_id: str
    service_type: WebhookServiceHealthReportReadyEventDataServiceType
    service_id: None | str
    network: WebhookServiceHealthReportReadyEventDataNetwork
    overall: None | str
    ready_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        report_id = self.report_id

        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id

        network: str = self.network

        overall: None | str
        overall = self.overall

        ready_at = self.ready_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reportId": report_id,
            "serviceType": service_type,
            "serviceId": service_id,
            "network": network,
            "overall": overall,
            "readyAt": ready_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        report_id = d.pop("reportId")

        service_type = check_webhook_service_health_report_ready_event_data_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        network = check_webhook_service_health_report_ready_event_data_network(d.pop("network"))




        def _parse_overall(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        overall = _parse_overall(d.pop("overall"))


        ready_at = datetime.datetime.fromisoformat(d.pop("readyAt"))




        webhook_service_health_report_ready_event_data = cls(
            report_id=report_id,
            service_type=service_type,
            service_id=service_id,
            network=network,
            overall=overall,
            ready_at=ready_at,
        )


        webhook_service_health_report_ready_event_data.additional_properties = d
        return webhook_service_health_report_ready_event_data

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
