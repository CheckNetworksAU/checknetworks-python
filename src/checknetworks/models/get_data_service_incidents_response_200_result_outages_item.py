from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.network_outage_affected_states_item import check_network_outage_affected_states_item
from ..models.network_outage_affected_states_item import NetworkOutageAffectedStatesItem
from ..models.network_outage_severity_type_1 import check_network_outage_severity_type_1
from ..models.network_outage_severity_type_1 import NetworkOutageSeverityType1
from ..models.network_outage_severity_type_2_type_1 import check_network_outage_severity_type_2_type_1
from ..models.network_outage_severity_type_2_type_1 import NetworkOutageSeverityType2Type1
from ..models.network_outage_severity_type_3_type_1 import check_network_outage_severity_type_3_type_1
from ..models.network_outage_severity_type_3_type_1 import NetworkOutageSeverityType3Type1
from ..models.network_outage_status import check_network_outage_status
from ..models.network_outage_status import NetworkOutageStatus
from ..models.network_outage_type import check_network_outage_type
from ..models.network_outage_type import NetworkOutageType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_data_service_incidents_response_200_result_outages_item_service_counts import GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts
  from ..models.get_data_service_incidents_response_200_result_outages_item_updates_item import GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem
  from ..models.network_outage_your_affected_services_type_0_item import NetworkOutageYourAffectedServicesType0Item





T = TypeVar("T", bound="GetDataServiceIncidentsResponse200ResultOutagesItem")



@_attrs_define
class GetDataServiceIncidentsResponse200ResultOutagesItem:
    """ 
        Attributes:
            updates (list[GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem]): Each update we posted on the
                outage, with its time, oldest first, so the newest is last. The list starts with the update that was current
                when we published the outage, and includes every one since. One given on time with nothing new to tell reads
                "There has been no material change to the outage." The newest of the others is the outage's `additionalInfo`.
            service_counts (GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts): The count of services the
                outage hit, by each of its `affectedServiceTypes`. It is null for a type we have no count of. Example:
                {'fixed_broadband': 40, 'fttp': None}.
            reference (str | Unset): The Check Networks outage reference Example: OUT-4K7P2M.
            title (str | Unset): Short plain-English description of the outage Example: Fibre break affecting Ballarat
                exchange.
            type_ (NetworkOutageType | Unset): Whether the outage is planned maintenance or an unplanned outage
            severity (NetworkOutageSeverityType1 | NetworkOutageSeverityType2Type1 | NetworkOutageSeverityType3Type1 | None
                | Unset): For an unplanned outage, its class under the Standard. `major` is at least 100,000 services or a whole
                State, for more than 60 minutes. `significant_local` is at least 1,000 regional or 250 remote services, for more
                than 6 or 3 hours. Null for planned maintenance.
            status (NetworkOutageStatus | Unset): Whether the outage is still in progress or has been resolved
            started_at (datetime.datetime | Unset): When the outage began, in UTC like every time the API returns
            resolved_at (datetime.datetime | None | Unset): When service was restored. Null while the outage is open.
            estimated_restoration_at (datetime.datetime | None | Unset): The current estimate for restoration. Null when
                there is no estimate yet. That is meaningful, not a placeholder.
            timezone (str | Unset): IANA timezone of the affected area, for showing the UTC times in local time Example:
                Australia/Sydney.
            affected_suburbs (list[str] | Unset): Affected suburbs/towns
            affected_states (list[NetworkOutageAffectedStatesItem] | Unset): Affected States/Territories
            affected_postcodes (list[str] | Unset): Affected postcodes
            affected_service_types (list[str] | Unset): Types of service affected
            affected_sites (list[str] | Unset): Our own sites affected (a data centre or exchange), by code and name.
                Planned maintenance at one of our sites names it here too, and is sent to every account with colocation or IP
                transit there.
            premises_affected (int | None | Unset): Number of premises affected. Null where Check Networks has no technical
                visibility of the count, and always null for planned maintenance.
            responsible_party (None | str | Unset): The carrier or carriage service provider responsible for resolving the
                outage. Null where Check Networks is itself responsible.
            cause (None | str | Unset): High-level cause. The literal value `withheld` means a cause is known but has been
                withheld from publication; null means no cause is recorded yet.
            cause_natural (bool | Unset): Whether the cause relates to a natural event or weather
            additional_info (None | str | Unset): Any further published detail about the outage
            first_published_at (datetime.datetime | None | Unset): When this register entry was first published
            last_rectified_at (datetime.datetime | None | Unset): When this register entry was last corrected, if it has
                been
            your_affected_service_count (int | None | Unset): How many of your services this outage hit, from the footprint
                we recorded when we published it. It is 0 when the outage reaches your area but none of your services. Null for
                planned maintenance, because we do not record which services a window touches. Example: 3.
            your_affected_services (list[NetworkOutageYourAffectedServicesType0Item] | None | Unset): Each of your services
                this outage hit, including your end users' services. Use it to tell them. Null for planned maintenance.
     """

    updates: list[GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem]
    service_counts: GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts
    reference: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: NetworkOutageType | Unset = UNSET
    severity: NetworkOutageSeverityType1 | NetworkOutageSeverityType2Type1 | NetworkOutageSeverityType3Type1 | None | Unset = UNSET
    status: NetworkOutageStatus | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    estimated_restoration_at: datetime.datetime | None | Unset = UNSET
    timezone: str | Unset = UNSET
    affected_suburbs: list[str] | Unset = UNSET
    affected_states: list[NetworkOutageAffectedStatesItem] | Unset = UNSET
    affected_postcodes: list[str] | Unset = UNSET
    affected_service_types: list[str] | Unset = UNSET
    affected_sites: list[str] | Unset = UNSET
    premises_affected: int | None | Unset = UNSET
    responsible_party: None | str | Unset = UNSET
    cause: None | str | Unset = UNSET
    cause_natural: bool | Unset = UNSET
    additional_info: None | str | Unset = UNSET
    first_published_at: datetime.datetime | None | Unset = UNSET
    last_rectified_at: datetime.datetime | None | Unset = UNSET
    your_affected_service_count: int | None | Unset = UNSET
    your_affected_services: list[NetworkOutageYourAffectedServicesType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_incidents_response_200_result_outages_item_service_counts import GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts # noqa: PLC0415
        from ..models.get_data_service_incidents_response_200_result_outages_item_updates_item import GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem # noqa: PLC0415
        from ..models.network_outage_your_affected_services_type_0_item import NetworkOutageYourAffectedServicesType0Item # noqa: PLC0415
        updates = []
        for updates_item_data in self.updates:
            updates_item = updates_item_data.to_dict()
            updates.append(updates_item)



        service_counts = self.service_counts.to_dict()

        reference = self.reference

        title = self.title

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        elif isinstance(self.severity, str):
            severity = self.severity
        elif isinstance(self.severity, str):
            severity = self.severity
        elif isinstance(self.severity, str):
            severity = self.severity
        else:
            severity = self.severity

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        estimated_restoration_at: None | str | Unset
        if isinstance(self.estimated_restoration_at, Unset):
            estimated_restoration_at = UNSET
        elif isinstance(self.estimated_restoration_at, datetime.datetime):
            estimated_restoration_at = self.estimated_restoration_at.isoformat()
        else:
            estimated_restoration_at = self.estimated_restoration_at

        timezone = self.timezone

        affected_suburbs: list[str] | Unset = UNSET
        if not isinstance(self.affected_suburbs, Unset):
            affected_suburbs = self.affected_suburbs



        affected_states: list[str] | Unset = UNSET
        if not isinstance(self.affected_states, Unset):
            affected_states = []
            for affected_states_item_data in self.affected_states:
                affected_states_item: str = affected_states_item_data
                affected_states.append(affected_states_item)



        affected_postcodes: list[str] | Unset = UNSET
        if not isinstance(self.affected_postcodes, Unset):
            affected_postcodes = self.affected_postcodes



        affected_service_types: list[str] | Unset = UNSET
        if not isinstance(self.affected_service_types, Unset):
            affected_service_types = self.affected_service_types



        affected_sites: list[str] | Unset = UNSET
        if not isinstance(self.affected_sites, Unset):
            affected_sites = self.affected_sites



        premises_affected: int | None | Unset
        if isinstance(self.premises_affected, Unset):
            premises_affected = UNSET
        else:
            premises_affected = self.premises_affected

        responsible_party: None | str | Unset
        if isinstance(self.responsible_party, Unset):
            responsible_party = UNSET
        else:
            responsible_party = self.responsible_party

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        else:
            cause = self.cause

        cause_natural = self.cause_natural

        additional_info: None | str | Unset
        if isinstance(self.additional_info, Unset):
            additional_info = UNSET
        else:
            additional_info = self.additional_info

        first_published_at: None | str | Unset
        if isinstance(self.first_published_at, Unset):
            first_published_at = UNSET
        elif isinstance(self.first_published_at, datetime.datetime):
            first_published_at = self.first_published_at.isoformat()
        else:
            first_published_at = self.first_published_at

        last_rectified_at: None | str | Unset
        if isinstance(self.last_rectified_at, Unset):
            last_rectified_at = UNSET
        elif isinstance(self.last_rectified_at, datetime.datetime):
            last_rectified_at = self.last_rectified_at.isoformat()
        else:
            last_rectified_at = self.last_rectified_at

        your_affected_service_count: int | None | Unset
        if isinstance(self.your_affected_service_count, Unset):
            your_affected_service_count = UNSET
        else:
            your_affected_service_count = self.your_affected_service_count

        your_affected_services: list[dict[str, Any]] | None | Unset
        if isinstance(self.your_affected_services, Unset):
            your_affected_services = UNSET
        elif isinstance(self.your_affected_services, list):
            your_affected_services = []
            for your_affected_services_type_0_item_data in self.your_affected_services:
                your_affected_services_type_0_item = your_affected_services_type_0_item_data.to_dict()
                your_affected_services.append(your_affected_services_type_0_item)


        else:
            your_affected_services = self.your_affected_services


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "updates": updates,
            "serviceCounts": service_counts,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if title is not UNSET:
            field_dict["title"] = title
        if type_ is not UNSET:
            field_dict["type"] = type_
        if severity is not UNSET:
            field_dict["severity"] = severity
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at
        if estimated_restoration_at is not UNSET:
            field_dict["estimatedRestorationAt"] = estimated_restoration_at
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if affected_suburbs is not UNSET:
            field_dict["affectedSuburbs"] = affected_suburbs
        if affected_states is not UNSET:
            field_dict["affectedStates"] = affected_states
        if affected_postcodes is not UNSET:
            field_dict["affectedPostcodes"] = affected_postcodes
        if affected_service_types is not UNSET:
            field_dict["affectedServiceTypes"] = affected_service_types
        if affected_sites is not UNSET:
            field_dict["affectedSites"] = affected_sites
        if premises_affected is not UNSET:
            field_dict["premisesAffected"] = premises_affected
        if responsible_party is not UNSET:
            field_dict["responsibleParty"] = responsible_party
        if cause is not UNSET:
            field_dict["cause"] = cause
        if cause_natural is not UNSET:
            field_dict["causeNatural"] = cause_natural
        if additional_info is not UNSET:
            field_dict["additionalInfo"] = additional_info
        if first_published_at is not UNSET:
            field_dict["firstPublishedAt"] = first_published_at
        if last_rectified_at is not UNSET:
            field_dict["lastRectifiedAt"] = last_rectified_at
        if your_affected_service_count is not UNSET:
            field_dict["yourAffectedServiceCount"] = your_affected_service_count
        if your_affected_services is not UNSET:
            field_dict["yourAffectedServices"] = your_affected_services

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_service_incidents_response_200_result_outages_item_service_counts import GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts # noqa: PLC0415
        from ..models.get_data_service_incidents_response_200_result_outages_item_updates_item import GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem # noqa: PLC0415
        from ..models.network_outage_your_affected_services_type_0_item import NetworkOutageYourAffectedServicesType0Item # noqa: PLC0415
        d = dict(src_dict)
        updates = []
        _updates = d.pop("updates")
        for updates_item_data in (_updates):
            updates_item = GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem.from_dict(updates_item_data)



            updates.append(updates_item)


        service_counts = GetDataServiceIncidentsResponse200ResultOutagesItemServiceCounts.from_dict(d.pop("serviceCounts"))




        reference = d.pop("reference", UNSET)

        title = d.pop("title", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: NetworkOutageType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_network_outage_type(_type_)




        def _parse_severity(data: object) -> NetworkOutageSeverityType1 | NetworkOutageSeverityType2Type1 | NetworkOutageSeverityType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                severity_type_1 = check_network_outage_severity_type_1(data)



                return severity_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                severity_type_2_type_1 = check_network_outage_severity_type_2_type_1(data)



                return severity_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                severity_type_3_type_1 = check_network_outage_severity_type_3_type_1(data)



                return severity_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkOutageSeverityType1 | NetworkOutageSeverityType2Type1 | NetworkOutageSeverityType3Type1 | None | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))


        _status = d.pop("status", UNSET)
        status: NetworkOutageStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_network_outage_status(_status)




        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at,  Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)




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


        def _parse_estimated_restoration_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                estimated_restoration_at_type_0 = datetime.datetime.fromisoformat(data)



                return estimated_restoration_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        estimated_restoration_at = _parse_estimated_restoration_at(d.pop("estimatedRestorationAt", UNSET))


        timezone = d.pop("timezone", UNSET)

        affected_suburbs = cast(list[str], d.pop("affectedSuburbs", UNSET))


        _affected_states = d.pop("affectedStates", UNSET)
        affected_states: list[NetworkOutageAffectedStatesItem] | Unset = UNSET
        if _affected_states is not UNSET:
            affected_states = []
            for affected_states_item_data in _affected_states:
                affected_states_item = check_network_outage_affected_states_item(affected_states_item_data)



                affected_states.append(affected_states_item)


        affected_postcodes = cast(list[str], d.pop("affectedPostcodes", UNSET))


        affected_service_types = cast(list[str], d.pop("affectedServiceTypes", UNSET))


        affected_sites = cast(list[str], d.pop("affectedSites", UNSET))


        def _parse_premises_affected(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        premises_affected = _parse_premises_affected(d.pop("premisesAffected", UNSET))


        def _parse_responsible_party(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        responsible_party = _parse_responsible_party(d.pop("responsibleParty", UNSET))


        def _parse_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))


        cause_natural = d.pop("causeNatural", UNSET)

        def _parse_additional_info(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_info = _parse_additional_info(d.pop("additionalInfo", UNSET))


        def _parse_first_published_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_published_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_published_at = _parse_first_published_at(d.pop("firstPublishedAt", UNSET))


        def _parse_last_rectified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_rectified_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_rectified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_rectified_at = _parse_last_rectified_at(d.pop("lastRectifiedAt", UNSET))


        def _parse_your_affected_service_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        your_affected_service_count = _parse_your_affected_service_count(d.pop("yourAffectedServiceCount", UNSET))


        def _parse_your_affected_services(data: object) -> list[NetworkOutageYourAffectedServicesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                your_affected_services_type_0 = []
                _your_affected_services_type_0 = data
                for your_affected_services_type_0_item_data in (_your_affected_services_type_0):
                    your_affected_services_type_0_item = NetworkOutageYourAffectedServicesType0Item.from_dict(your_affected_services_type_0_item_data)



                    your_affected_services_type_0.append(your_affected_services_type_0_item)

                return your_affected_services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NetworkOutageYourAffectedServicesType0Item] | None | Unset, data)

        your_affected_services = _parse_your_affected_services(d.pop("yourAffectedServices", UNSET))


        get_data_service_incidents_response_200_result_outages_item = cls(
            updates=updates,
            service_counts=service_counts,
            reference=reference,
            title=title,
            type_=type_,
            severity=severity,
            status=status,
            started_at=started_at,
            resolved_at=resolved_at,
            estimated_restoration_at=estimated_restoration_at,
            timezone=timezone,
            affected_suburbs=affected_suburbs,
            affected_states=affected_states,
            affected_postcodes=affected_postcodes,
            affected_service_types=affected_service_types,
            affected_sites=affected_sites,
            premises_affected=premises_affected,
            responsible_party=responsible_party,
            cause=cause,
            cause_natural=cause_natural,
            additional_info=additional_info,
            first_published_at=first_published_at,
            last_rectified_at=last_rectified_at,
            your_affected_service_count=your_affected_service_count,
            your_affected_services=your_affected_services,
        )


        get_data_service_incidents_response_200_result_outages_item.additional_properties = d
        return get_data_service_incidents_response_200_result_outages_item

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
