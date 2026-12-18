from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_degradation_data_status import check_webhook_degradation_data_status
from ..models.webhook_degradation_data_status import WebhookDegradationDataStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookDegradationData")



@_attrs_define
class WebhookDegradationData:
    """ A potential service degradation, as the public status page shows it, plus how many of your data services are at its
    POIs and where to read it over the API.

        Attributes:
            reference (str): The degradation's reference. `GET /degradations/{reference}` reads it.
            title (str): Plain-English title, as on the public status page.
            status (WebhookDegradationDataStatus): `open` until the extra capacity is in place, then `resolved`.
            area (str): The affected points of interconnect by name, e.g. `Brisbane, Parramatta`, or `Area to be confirmed`.
                `GET /degradations/{reference}` lists their codes in `pois`.
            opened_at (datetime.datetime): When we opened the degradation.
            url (str): Where to read the degradation over the API, `GET /degradations/{reference}`. It answers its current
                state, so you can catch up after a missed event. Example:
                https://api.checknetworks.tools/v2/degradations/SD-3KQ7ZP.
            your_affected_service_count (int): Your live data services at the affected POIs.
            impact (None | str | Unset): What customers may notice until the capacity is added.
            expected_resolution_at (datetime.datetime | None | Unset): When we expect the extra capacity to be in place.
                Null until we have a date.
            resolved_at (datetime.datetime | None | Unset): When the extra capacity was in place. Null while it is open.
     """

    reference: str
    title: str
    status: WebhookDegradationDataStatus
    area: str
    opened_at: datetime.datetime
    url: str
    your_affected_service_count: int
    impact: None | str | Unset = UNSET
    expected_resolution_at: datetime.datetime | None | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        title = self.title

        status: str = self.status

        area = self.area

        opened_at = self.opened_at.isoformat()

        url = self.url

        your_affected_service_count = self.your_affected_service_count

        impact: None | str | Unset
        if isinstance(self.impact, Unset):
            impact = UNSET
        else:
            impact = self.impact

        expected_resolution_at: None | str | Unset
        if isinstance(self.expected_resolution_at, Unset):
            expected_resolution_at = UNSET
        elif isinstance(self.expected_resolution_at, datetime.datetime):
            expected_resolution_at = self.expected_resolution_at.isoformat()
        else:
            expected_resolution_at = self.expected_resolution_at

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "title": title,
            "status": status,
            "area": area,
            "openedAt": opened_at,
            "url": url,
            "yourAffectedServiceCount": your_affected_service_count,
        })
        if impact is not UNSET:
            field_dict["impact"] = impact
        if expected_resolution_at is not UNSET:
            field_dict["expectedResolutionAt"] = expected_resolution_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference")

        title = d.pop("title")

        status = check_webhook_degradation_data_status(d.pop("status"))




        area = d.pop("area")

        opened_at = datetime.datetime.fromisoformat(d.pop("openedAt"))




        url = d.pop("url")

        your_affected_service_count = d.pop("yourAffectedServiceCount")

        def _parse_impact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        impact = _parse_impact(d.pop("impact", UNSET))


        def _parse_expected_resolution_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_resolution_at_type_0 = datetime.datetime.fromisoformat(data)



                return expected_resolution_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_resolution_at = _parse_expected_resolution_at(d.pop("expectedResolutionAt", UNSET))


        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


        webhook_degradation_data = cls(
            reference=reference,
            title=title,
            status=status,
            area=area,
            opened_at=opened_at,
            url=url,
            your_affected_service_count=your_affected_service_count,
            impact=impact,
            expected_resolution_at=expected_resolution_at,
            resolved_at=resolved_at,
        )


        webhook_degradation_data.additional_properties = d
        return webhook_degradation_data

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
