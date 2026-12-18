from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_maintenance_data_status import check_webhook_maintenance_data_status
from ..models.webhook_maintenance_data_status import WebhookMaintenanceDataStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookMaintenanceData")



@_attrs_define
class WebhookMaintenanceData:
    """ Planned maintenance in an `outage.*` event, as the public status page shows it.

        Attributes:
            planned (bool): True for planned maintenance. An unplanned outage has `planned` false.
            reference (str): The maintenance window's reference.
            title (str): Plain-English title, as on the public status page.
            status (WebhookMaintenanceDataStatus): Where the window is: `scheduled` before it starts, `in_progress` during
                it, then `completed`, or `cancelled` if it will not go ahead.
            window_start (datetime.datetime): When the window starts.
            window_end (datetime.datetime): When the window ends.
            impact (None | str | Unset): What customers will notice during the window.
            area (str | Unset): The suburbs, postcodes and States the window covers, then any of our own sites it is at, by
                code and name, as on the status page. `Network-wide` when the window names none.
            services (str | Unset): The kinds of service the window affects, by name, as on the status page, with Colocation
                and IP transit when it is at one of our sites. `All services` when the window names none.
            url (str | Unset): The maintenance on the public status page.
     """

    planned: bool
    reference: str
    title: str
    status: WebhookMaintenanceDataStatus
    window_start: datetime.datetime
    window_end: datetime.datetime
    impact: None | str | Unset = UNSET
    area: str | Unset = UNSET
    services: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        planned = self.planned

        reference = self.reference

        title = self.title

        status: str = self.status

        window_start = self.window_start.isoformat()

        window_end = self.window_end.isoformat()

        impact: None | str | Unset
        if isinstance(self.impact, Unset):
            impact = UNSET
        else:
            impact = self.impact

        area = self.area

        services = self.services

        url = self.url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "planned": planned,
            "reference": reference,
            "title": title,
            "status": status,
            "windowStart": window_start,
            "windowEnd": window_end,
        })
        if impact is not UNSET:
            field_dict["impact"] = impact
        if area is not UNSET:
            field_dict["area"] = area
        if services is not UNSET:
            field_dict["services"] = services
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        planned = d.pop("planned")

        reference = d.pop("reference")

        title = d.pop("title")

        status = check_webhook_maintenance_data_status(d.pop("status"))




        window_start = datetime.datetime.fromisoformat(d.pop("windowStart"))




        window_end = datetime.datetime.fromisoformat(d.pop("windowEnd"))




        def _parse_impact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        impact = _parse_impact(d.pop("impact", UNSET))


        area = d.pop("area", UNSET)

        services = d.pop("services", UNSET)

        url = d.pop("url", UNSET)

        webhook_maintenance_data = cls(
            planned=planned,
            reference=reference,
            title=title,
            status=status,
            window_start=window_start,
            window_end=window_end,
            impact=impact,
            area=area,
            services=services,
            url=url,
        )


        webhook_maintenance_data.additional_properties = d
        return webhook_maintenance_data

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
