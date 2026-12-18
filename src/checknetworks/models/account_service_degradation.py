from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_degradation_status import check_service_degradation_status
from ..models.service_degradation_status import ServiceDegradationStatus
from ..models.service_degradation_type import check_service_degradation_type
from ..models.service_degradation_type import ServiceDegradationType
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_service_degradation_pois_item import AccountServiceDegradationPoisItem
  from ..models.account_service_degradation_updates_item import AccountServiceDegradationUpdatesItem





T = TypeVar("T", bound="AccountServiceDegradation")



@_attrs_define
class AccountServiceDegradation:
    """ 
        Attributes:
            reference (str):  Example: SD-3KQ7ZP.
            title (str):
            type_ (ServiceDegradationType):
            status (ServiceDegradationStatus):
            started_at (datetime.datetime): When we opened it, in UTC.
            resolved_at (datetime.datetime | None):
            estimated_restoration_at (datetime.datetime | None): When we expect the extra capacity to be in place. Null
                until we have a date.
            timezone (str):  Example: Australia/Sydney.
            area (str): The affected points of interconnect by name, e.g. `Brisbane, Parramatta`, or `Area to be confirmed`.
                `GET /degradations/{reference}` lists their codes in `pois`.
            additional_info (None | str): What end users may notice until the capacity is added.
            url (str): Where the status site lists it.
            pois (list[AccountServiceDegradationPoisItem]): Every point of interconnect it covers, by code. Some may be POIs
                where you have no service.
            updated_at (datetime.datetime | None): When it last changed, in UTC: the expected date, the POIs, what we tell
                customers, or its closing. `additionalInfo` and `estimatedRestorationAt` hold what is current; `updates` keeps
                each notice as it was sent.
            your_affected_service_count (int): Your live data services at its POIs now, the count its `degradation.*` events
                carry. 0 on a resolved one at POIs where you no longer have a service. Example: 3.
            updates (list[AccountServiceDegradationUpdatesItem]): Each notice as we sent it, oldest first, from opening to
                closing.
     """

    reference: str
    title: str
    type_: ServiceDegradationType
    status: ServiceDegradationStatus
    started_at: datetime.datetime
    resolved_at: datetime.datetime | None
    estimated_restoration_at: datetime.datetime | None
    timezone: str
    area: str
    additional_info: None | str
    url: str
    pois: list[AccountServiceDegradationPoisItem]
    updated_at: datetime.datetime | None
    your_affected_service_count: int
    updates: list[AccountServiceDegradationUpdatesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_service_degradation_pois_item import AccountServiceDegradationPoisItem # noqa: PLC0415
        from ..models.account_service_degradation_updates_item import AccountServiceDegradationUpdatesItem # noqa: PLC0415
        reference = self.reference

        title = self.title

        type_: str = self.type_

        status: str = self.status

        started_at = self.started_at.isoformat()

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        estimated_restoration_at: None | str
        if isinstance(self.estimated_restoration_at, datetime.datetime):
            estimated_restoration_at = self.estimated_restoration_at.isoformat()
        else:
            estimated_restoration_at = self.estimated_restoration_at

        timezone = self.timezone

        area = self.area

        additional_info: None | str
        additional_info = self.additional_info

        url = self.url

        pois = []
        for pois_item_data in self.pois:
            pois_item = pois_item_data.to_dict()
            pois.append(pois_item)



        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        your_affected_service_count = self.your_affected_service_count

        updates = []
        for updates_item_data in self.updates:
            updates_item = updates_item_data.to_dict()
            updates.append(updates_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "title": title,
            "type": type_,
            "status": status,
            "startedAt": started_at,
            "resolvedAt": resolved_at,
            "estimatedRestorationAt": estimated_restoration_at,
            "timezone": timezone,
            "area": area,
            "additionalInfo": additional_info,
            "url": url,
            "pois": pois,
            "updatedAt": updated_at,
            "yourAffectedServiceCount": your_affected_service_count,
            "updates": updates,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_service_degradation_pois_item import AccountServiceDegradationPoisItem # noqa: PLC0415
        from ..models.account_service_degradation_updates_item import AccountServiceDegradationUpdatesItem # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference")

        title = d.pop("title")

        type_ = check_service_degradation_type(d.pop("type"))




        status = check_service_degradation_status(d.pop("status"))




        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))




        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt"))


        def _parse_estimated_restoration_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                estimated_restoration_at_type_0 = datetime.datetime.fromisoformat(data)



                return estimated_restoration_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        estimated_restoration_at = _parse_estimated_restoration_at(d.pop("estimatedRestorationAt"))


        timezone = d.pop("timezone")

        area = d.pop("area")

        def _parse_additional_info(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        additional_info = _parse_additional_info(d.pop("additionalInfo"))


        url = d.pop("url")

        pois = []
        _pois = d.pop("pois")
        for pois_item_data in (_pois):
            pois_item = AccountServiceDegradationPoisItem.from_dict(pois_item_data)



            pois.append(pois_item)


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        your_affected_service_count = d.pop("yourAffectedServiceCount")

        updates = []
        _updates = d.pop("updates")
        for updates_item_data in (_updates):
            updates_item = AccountServiceDegradationUpdatesItem.from_dict(updates_item_data)



            updates.append(updates_item)


        account_service_degradation = cls(
            reference=reference,
            title=title,
            type_=type_,
            status=status,
            started_at=started_at,
            resolved_at=resolved_at,
            estimated_restoration_at=estimated_restoration_at,
            timezone=timezone,
            area=area,
            additional_info=additional_info,
            url=url,
            pois=pois,
            updated_at=updated_at,
            your_affected_service_count=your_affected_service_count,
            updates=updates,
        )


        account_service_degradation.additional_properties = d
        return account_service_degradation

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
