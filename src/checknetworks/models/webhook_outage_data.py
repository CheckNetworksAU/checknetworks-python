from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_outage_data_affected_service_types_item import check_webhook_outage_data_affected_service_types_item
from ..models.webhook_outage_data_affected_service_types_item import WebhookOutageDataAffectedServiceTypesItem
from ..models.webhook_outage_data_cause_type_1 import check_webhook_outage_data_cause_type_1
from ..models.webhook_outage_data_cause_type_1 import WebhookOutageDataCauseType1
from ..models.webhook_outage_data_cause_type_2_type_1 import check_webhook_outage_data_cause_type_2_type_1
from ..models.webhook_outage_data_cause_type_2_type_1 import WebhookOutageDataCauseType2Type1
from ..models.webhook_outage_data_cause_type_3_type_1 import check_webhook_outage_data_cause_type_3_type_1
from ..models.webhook_outage_data_cause_type_3_type_1 import WebhookOutageDataCauseType3Type1
from ..models.webhook_outage_data_status import check_webhook_outage_data_status
from ..models.webhook_outage_data_status import WebhookOutageDataStatus
from ..models.webhook_outage_data_type import check_webhook_outage_data_type
from ..models.webhook_outage_data_type import WebhookOutageDataType
from ..models.webhook_outage_data_your_affected_service_types_item import check_webhook_outage_data_your_affected_service_types_item
from ..models.webhook_outage_data_your_affected_service_types_item import WebhookOutageDataYourAffectedServiceTypesItem
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookOutageData")



@_attrs_define
class WebhookOutageData:
    """ An unplanned outage in an `outage.*` event: the outage as `GET /outages` publishes it, with `planned` false and
    `yourAffectedServiceCount` and `yourAffectedServiceTypes` added.

        Attributes:
            planned (bool | Unset): False for an unplanned outage. Planned maintenance has `planned` true.
            reference (str | Unset): The register reference for this outage.
            title (str | Unset): Plain-English title, as on the public status page.
            type_ (WebhookOutageDataType | Unset): Major or significant local outage (the register's outage type).
            status (WebhookOutageDataStatus | Unset): Whether the outage is still in progress or has been resolved.
            started_at (datetime.datetime | None | Unset): When the outage began, in the outage's `timezone`.
            resolved_at (datetime.datetime | None | Unset): When service was restored, in the outage's `timezone`. Null
                while the outage is open.
            estimated_restoration_at (datetime.datetime | None | Unset): The current estimate for restoration, in the
                outage's `timezone`. Null when there is no estimate yet.
            timezone (str | Unset): The zone the timestamps above are rendered in.
            affected_suburbs (list[str] | Unset): Affected suburbs and towns.
            affected_states (list[str] | Unset): Affected States and Territories.
            affected_postcodes (list[str] | Unset): Affected postcodes.
            affected_sites (list[str] | Unset): Our own sites affected (a data centre or exchange), by name.
            affected_service_types (list[WebhookOutageDataAffectedServiceTypesItem] | Unset): The service types affected:
                Schedule 1's, and our own product lines `sms`, `fax`, `hosted_pbx`, `microsoft_teams` and `portals_api`.
            premises_affected (int | None | Unset): Approximate premises affected; null where we have no technical
                visibility.
            responsible_party (None | str | Unset): Who is resolving it, where it isn't us; null otherwise (the register
                shows "Not Applicable").
            cause (None | Unset | WebhookOutageDataCauseType1 | WebhookOutageDataCauseType2Type1 |
                WebhookOutageDataCauseType3Type1): The high-level cause. `withheld` where the cause is not disclosable. We say
                so explicitly rather than send null, so you do not mistake it for missing data. Null means no cause is recorded
                yet.
            cause_natural (bool | Unset): Whether the cause relates to a natural event or the weather.
            additional_info (None | str | Unset): The latest update in plain words, as on the status page. You may pass it
                on to your end users.
            first_published_at (datetime.datetime | None | Unset): When this register entry was first published.
            last_rectified_at (datetime.datetime | None | Unset): When this register entry was last corrected, if it has
                been.
            your_affected_service_count (int | Unset): How many of YOUR services fall in the outage's scope. It includes
                services attributed to your own retail end users, which are yours to relay to. Use it to tell "one site" from
                "everything you have in that area" without cross-referencing your inventory.
            your_affected_service_types (list[WebhookOutageDataYourAffectedServiceTypesItem] | Unset): Which kinds of your
                services are affected: data, voice, mobile, colocation, transit, or our own product lines `sms`, `fax`,
                `hosted_pbx` and `teams`, each matched on your own services of that product. `platform` is our portals and API,
                which reach every account.
     """

    planned: bool | Unset = UNSET
    reference: str | Unset = UNSET
    title: str | Unset = UNSET
    type_: WebhookOutageDataType | Unset = UNSET
    status: WebhookOutageDataStatus | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    estimated_restoration_at: datetime.datetime | None | Unset = UNSET
    timezone: str | Unset = UNSET
    affected_suburbs: list[str] | Unset = UNSET
    affected_states: list[str] | Unset = UNSET
    affected_postcodes: list[str] | Unset = UNSET
    affected_sites: list[str] | Unset = UNSET
    affected_service_types: list[WebhookOutageDataAffectedServiceTypesItem] | Unset = UNSET
    premises_affected: int | None | Unset = UNSET
    responsible_party: None | str | Unset = UNSET
    cause: None | Unset | WebhookOutageDataCauseType1 | WebhookOutageDataCauseType2Type1 | WebhookOutageDataCauseType3Type1 = UNSET
    cause_natural: bool | Unset = UNSET
    additional_info: None | str | Unset = UNSET
    first_published_at: datetime.datetime | None | Unset = UNSET
    last_rectified_at: datetime.datetime | None | Unset = UNSET
    your_affected_service_count: int | Unset = UNSET
    your_affected_service_types: list[WebhookOutageDataYourAffectedServiceTypesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        planned = self.planned

        reference = self.reference

        title = self.title

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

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
            affected_states = self.affected_states



        affected_postcodes: list[str] | Unset = UNSET
        if not isinstance(self.affected_postcodes, Unset):
            affected_postcodes = self.affected_postcodes



        affected_sites: list[str] | Unset = UNSET
        if not isinstance(self.affected_sites, Unset):
            affected_sites = self.affected_sites



        affected_service_types: list[str] | Unset = UNSET
        if not isinstance(self.affected_service_types, Unset):
            affected_service_types = []
            for affected_service_types_item_data in self.affected_service_types:
                affected_service_types_item: str = affected_service_types_item_data
                affected_service_types.append(affected_service_types_item)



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
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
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

        your_affected_service_count = self.your_affected_service_count

        your_affected_service_types: list[str] | Unset = UNSET
        if not isinstance(self.your_affected_service_types, Unset):
            your_affected_service_types = []
            for your_affected_service_types_item_data in self.your_affected_service_types:
                your_affected_service_types_item: str = your_affected_service_types_item_data
                your_affected_service_types.append(your_affected_service_types_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if planned is not UNSET:
            field_dict["planned"] = planned
        if reference is not UNSET:
            field_dict["reference"] = reference
        if title is not UNSET:
            field_dict["title"] = title
        if type_ is not UNSET:
            field_dict["type"] = type_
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
        if affected_sites is not UNSET:
            field_dict["affectedSites"] = affected_sites
        if affected_service_types is not UNSET:
            field_dict["affectedServiceTypes"] = affected_service_types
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
        if your_affected_service_types is not UNSET:
            field_dict["yourAffectedServiceTypes"] = your_affected_service_types

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        planned = d.pop("planned", UNSET)

        reference = d.pop("reference", UNSET)

        title = d.pop("title", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: WebhookOutageDataType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_outage_data_type(_type_)




        _status = d.pop("status", UNSET)
        status: WebhookOutageDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_outage_data_status(_status)




        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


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


        affected_states = cast(list[str], d.pop("affectedStates", UNSET))


        affected_postcodes = cast(list[str], d.pop("affectedPostcodes", UNSET))


        affected_sites = cast(list[str], d.pop("affectedSites", UNSET))


        _affected_service_types = d.pop("affectedServiceTypes", UNSET)
        affected_service_types: list[WebhookOutageDataAffectedServiceTypesItem] | Unset = UNSET
        if _affected_service_types is not UNSET:
            affected_service_types = []
            for affected_service_types_item_data in _affected_service_types:
                affected_service_types_item = check_webhook_outage_data_affected_service_types_item(affected_service_types_item_data)



                affected_service_types.append(affected_service_types_item)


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


        def _parse_cause(data: object) -> None | Unset | WebhookOutageDataCauseType1 | WebhookOutageDataCauseType2Type1 | WebhookOutageDataCauseType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cause_type_1 = check_webhook_outage_data_cause_type_1(data)



                return cause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cause_type_2_type_1 = check_webhook_outage_data_cause_type_2_type_1(data)



                return cause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cause_type_3_type_1 = check_webhook_outage_data_cause_type_3_type_1(data)



                return cause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookOutageDataCauseType1 | WebhookOutageDataCauseType2Type1 | WebhookOutageDataCauseType3Type1, data)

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


        your_affected_service_count = d.pop("yourAffectedServiceCount", UNSET)

        _your_affected_service_types = d.pop("yourAffectedServiceTypes", UNSET)
        your_affected_service_types: list[WebhookOutageDataYourAffectedServiceTypesItem] | Unset = UNSET
        if _your_affected_service_types is not UNSET:
            your_affected_service_types = []
            for your_affected_service_types_item_data in _your_affected_service_types:
                your_affected_service_types_item = check_webhook_outage_data_your_affected_service_types_item(your_affected_service_types_item_data)



                your_affected_service_types.append(your_affected_service_types_item)


        webhook_outage_data = cls(
            planned=planned,
            reference=reference,
            title=title,
            type_=type_,
            status=status,
            started_at=started_at,
            resolved_at=resolved_at,
            estimated_restoration_at=estimated_restoration_at,
            timezone=timezone,
            affected_suburbs=affected_suburbs,
            affected_states=affected_states,
            affected_postcodes=affected_postcodes,
            affected_sites=affected_sites,
            affected_service_types=affected_service_types,
            premises_affected=premises_affected,
            responsible_party=responsible_party,
            cause=cause,
            cause_natural=cause_natural,
            additional_info=additional_info,
            first_published_at=first_published_at,
            last_rectified_at=last_rectified_at,
            your_affected_service_count=your_affected_service_count,
            your_affected_service_types=your_affected_service_types,
        )


        webhook_outage_data.additional_properties = d
        return webhook_outage_data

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
