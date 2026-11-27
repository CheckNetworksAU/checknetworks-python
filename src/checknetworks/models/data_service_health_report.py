from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_health_report_network import check_data_service_health_report_network
from ..models.data_service_health_report_network import DataServiceHealthReportNetwork
from ..models.data_service_health_report_overall_type_1 import check_data_service_health_report_overall_type_1
from ..models.data_service_health_report_overall_type_1 import DataServiceHealthReportOverallType1
from ..models.data_service_health_report_overall_type_2_type_1 import check_data_service_health_report_overall_type_2_type_1
from ..models.data_service_health_report_overall_type_2_type_1 import DataServiceHealthReportOverallType2Type1
from ..models.data_service_health_report_overall_type_3_type_1 import check_data_service_health_report_overall_type_3_type_1
from ..models.data_service_health_report_overall_type_3_type_1 import DataServiceHealthReportOverallType3Type1
from ..models.data_service_health_report_status import check_data_service_health_report_status
from ..models.data_service_health_report_status import DataServiceHealthReportStatus
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_service_health_report_checks_item import DataServiceHealthReportChecksItem





T = TypeVar("T", bound="DataServiceHealthReport")



@_attrs_define
class DataServiceHealthReport:
    """ One health report on a data service, in the same shape on every network. `overall` is the result the portal's
    service page shows.

        Attributes:
            id (str): The report's id. Read it again with `GET /data/health/{id}`. Example: HRI000000004847.
            service_id (str): The service's product reference. It is a PRI or an Opticomm product. Example: PRI000123456789.
            network (DataServiceHealthReportNetwork): The access network the service is on.
            status (DataServiceHealthReportStatus): `pending` until the carrier answers. The `serviceHealth.reportReady`
                webhook says when a report is complete.
            overall (DataServiceHealthReportOverallType1 | DataServiceHealthReportOverallType2Type1 |
                DataServiceHealthReportOverallType3Type1 | None): The report's overall result, as the portal shows it. Null
                while pending, or when the carrier gave none. Example: green.
            summary (None | str): The carrier's summary of the report, when it gives one.
            alert_message (None | str): The carrier's alert, when the report raised one.
            requested_at (datetime.datetime | None): When the report was asked for.
            checks (list[DataServiceHealthReportChecksItem]): Each measurement in the report. Empty while pending. An NBN
                report lists its Connectivity, Performance and Stability roll-up first, under `Overview`.
     """

    id: str
    service_id: str
    network: DataServiceHealthReportNetwork
    status: DataServiceHealthReportStatus
    overall: DataServiceHealthReportOverallType1 | DataServiceHealthReportOverallType2Type1 | DataServiceHealthReportOverallType3Type1 | None
    summary: None | str
    alert_message: None | str
    requested_at: datetime.datetime | None
    checks: list[DataServiceHealthReportChecksItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_health_report_checks_item import DataServiceHealthReportChecksItem # noqa: PLC0415
        id = self.id

        service_id = self.service_id

        network: str = self.network

        status: str = self.status

        overall: None | str
        if isinstance(self.overall, str):
            overall = self.overall
        elif isinstance(self.overall, str):
            overall = self.overall
        elif isinstance(self.overall, str):
            overall = self.overall
        else:
            overall = self.overall

        summary: None | str
        summary = self.summary

        alert_message: None | str
        alert_message = self.alert_message

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceId": service_id,
            "network": network,
            "status": status,
            "overall": overall,
            "summary": summary,
            "alertMessage": alert_message,
            "requestedAt": requested_at,
            "checks": checks,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_health_report_checks_item import DataServiceHealthReportChecksItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        service_id = d.pop("serviceId")

        network = check_data_service_health_report_network(d.pop("network"))




        status = check_data_service_health_report_status(d.pop("status"))




        def _parse_overall(data: object) -> DataServiceHealthReportOverallType1 | DataServiceHealthReportOverallType2Type1 | DataServiceHealthReportOverallType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                overall_type_1 = check_data_service_health_report_overall_type_1(data)



                return overall_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                overall_type_2_type_1 = check_data_service_health_report_overall_type_2_type_1(data)



                return overall_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                overall_type_3_type_1 = check_data_service_health_report_overall_type_3_type_1(data)



                return overall_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceHealthReportOverallType1 | DataServiceHealthReportOverallType2Type1 | DataServiceHealthReportOverallType3Type1 | None, data)

        overall = _parse_overall(d.pop("overall"))


        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))


        def _parse_alert_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        alert_message = _parse_alert_message(d.pop("alertMessage"))


        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        checks = []
        _checks = d.pop("checks")
        for checks_item_data in (_checks):
            checks_item = DataServiceHealthReportChecksItem.from_dict(checks_item_data)



            checks.append(checks_item)


        data_service_health_report = cls(
            id=id,
            service_id=service_id,
            network=network,
            status=status,
            overall=overall,
            summary=summary,
            alert_message=alert_message,
            requested_at=requested_at,
            checks=checks,
        )


        data_service_health_report.additional_properties = d
        return data_service_health_report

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
