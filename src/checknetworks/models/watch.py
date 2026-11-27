from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.watch_status import check_watch_status
from ..models.watch_status import WatchStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="Watch")



@_attrs_define
class Watch:
    """ A subscription that emails one or more people when something we track changes. The human-facing counterpart to a
    webhook.

        Attributes:
            id (str | Unset): The watch's identifier. Use it to fetch or remove the watch. Example:
                01J9ZC8Q6H0000000000000000.
            reference (str | Unset): What is being watched. It is an order reference, a technician appointment reference, a
                service identifier or an outage reference. An order reference is either the carrier's, such as
                `OPO000000230683`, or ours, `PND…`. Both address the same order. A service identifier is a carrier service id or
                a trunk's SIP username. Example: OPO000000230683.
            reference_type (str | Unset): The kind of thing `reference` names. We work it out from the reference, so you
                never send it. It tells you which group in `GET /watch/event-types` applies to this watch. Treat it as an open
                set. Do not switch on it exhaustively, because we add more kinds over time. Example: order.
            supplier (None | str | Unset): The carrier the watched reference belongs to, filled in from the order. Null on a
                watch that is not carrier-specific. Example: opticomm.
            event_types (list[str] | None | Unset): Which events this watch notifies on. Null means every event. Null is the
                default.
            emails (list[str] | Unset): Where we send notifications. We lowercase and de-duplicate them on save. Example:
                ['noc@example.com'].
            status (WatchStatus | Unset): Removing a watch sets it to `disabled`. We keep the record, and watching the same
                reference again re-enables it. Example: active.
            last_notified_at (datetime.datetime | None | Unset): When this watch last caused an email to be sent.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | None | Unset): When the watch last changed, in UTC.
     """

    id: str | Unset = UNSET
    reference: str | Unset = UNSET
    reference_type: str | Unset = UNSET
    supplier: None | str | Unset = UNSET
    event_types: list[str] | None | Unset = UNSET
    emails: list[str] | Unset = UNSET
    status: WatchStatus | Unset = UNSET
    last_notified_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        reference = self.reference

        reference_type = self.reference_type

        supplier: None | str | Unset
        if isinstance(self.supplier, Unset):
            supplier = UNSET
        else:
            supplier = self.supplier

        event_types: list[str] | None | Unset
        if isinstance(self.event_types, Unset):
            event_types = UNSET
        elif isinstance(self.event_types, list):
            event_types = self.event_types


        else:
            event_types = self.event_types

        emails: list[str] | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails



        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        last_notified_at: None | str | Unset
        if isinstance(self.last_notified_at, Unset):
            last_notified_at = UNSET
        elif isinstance(self.last_notified_at, datetime.datetime):
            last_notified_at = self.last_notified_at.isoformat()
        else:
            last_notified_at = self.last_notified_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if reference is not UNSET:
            field_dict["reference"] = reference
        if reference_type is not UNSET:
            field_dict["referenceType"] = reference_type
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if event_types is not UNSET:
            field_dict["eventTypes"] = event_types
        if emails is not UNSET:
            field_dict["emails"] = emails
        if status is not UNSET:
            field_dict["status"] = status
        if last_notified_at is not UNSET:
            field_dict["lastNotifiedAt"] = last_notified_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        reference = d.pop("reference", UNSET)

        reference_type = d.pop("referenceType", UNSET)

        def _parse_supplier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier = _parse_supplier(d.pop("supplier", UNSET))


        def _parse_event_types(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                event_types_type_0 = cast(list[str], data)

                return event_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        event_types = _parse_event_types(d.pop("eventTypes", UNSET))


        emails = cast(list[str], d.pop("emails", UNSET))


        _status = d.pop("status", UNSET)
        status: WatchStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_watch_status(_status)




        def _parse_last_notified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_notified_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_notified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_notified_at = _parse_last_notified_at(d.pop("lastNotifiedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        watch = cls(
            id=id,
            reference=reference,
            reference_type=reference_type,
            supplier=supplier,
            event_types=event_types,
            emails=emails,
            status=status,
            last_notified_at=last_notified_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        watch.additional_properties = d
        return watch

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
