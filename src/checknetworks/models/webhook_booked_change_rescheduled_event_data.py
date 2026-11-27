from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booked_change_kind import BookedChangeKind
from ..models.booked_change_kind import check_booked_change_kind
from ..models.booked_change_service_type import BookedChangeServiceType
from ..models.booked_change_service_type import check_booked_change_service_type
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.booked_change_booked_by import BookedChangeBookedBy
  from ..models.booked_change_side import BookedChangeSide





T = TypeVar("T", bound="WebhookBookedChangeRescheduledEventData")



@_attrs_define
class WebhookBookedChangeRescheduledEventData:
    """ 
        Attributes:
            id (UUID): The booked change's id, for `DELETE /account/booked-changes/{id}`.
            kind (BookedChangeKind): `disconnect` is a data service disconnect booked for a later day. `planChange` is a
                trunk plan or channel change booked for the next billing cycle.
            service_type (BookedChangeServiceType):
            service_id (str): For a data service, its `id`, as `GET /data/services/{ref}` takes it. For a trunk, its
                `sipUsername`, or else its `id`. Example: PRI000123456789.
            trunk_id (None | UUID): The trunk's `id` for a plan change. Null for a data service.
            from_ (BookedChangeSide): One side of a booked change. A disconnect moves `status` from the service's status now
                to `Cancelled`. A plan change moves `plan` and `channels`.
            to (BookedChangeSide): One side of a booked change. A disconnect moves `status` from the service's status now to
                `Cancelled`. A plan change moves `plan` and `channels`.
            effective_on (datetime.date): The day it takes effect. A disconnect goes to the carrier at the start of that
                day, Sydney time. A plan change applies on that day, which is the 1st of a month.
            booked_by (BookedChangeBookedBy):
            booked_at (datetime.datetime | None):
            held (bool): True when we are holding a booked disconnect for a person to decide, because the carrier could not
                take it. It does not go on `effectiveOn` until we send, move or cancel it. A `bookedChange.*` event tells you
                which. `effectiveOn` stays the day it was booked for. Always false for a plan change.
            previous_effective_on (datetime.date | None): The day the change was due on before it was moved, in Sydney time.
                Null when it had no day, because we held it to check after its day came. Example: 2026-02-03.
     """

    id: UUID
    kind: BookedChangeKind
    service_type: BookedChangeServiceType
    service_id: str
    trunk_id: None | UUID
    from_: BookedChangeSide
    to: BookedChangeSide
    effective_on: datetime.date
    booked_by: BookedChangeBookedBy
    booked_at: datetime.datetime | None
    held: bool
    previous_effective_on: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booked_change_booked_by import BookedChangeBookedBy # noqa: PLC0415
        from ..models.booked_change_side import BookedChangeSide # noqa: PLC0415
        id = str(self.id)

        kind: str = self.kind

        service_type: str = self.service_type

        service_id = self.service_id

        trunk_id: None | str
        if isinstance(self.trunk_id, UUID):
            trunk_id = str(self.trunk_id)
        else:
            trunk_id = self.trunk_id

        from_ = self.from_.to_dict()

        to = self.to.to_dict()

        effective_on = self.effective_on.isoformat()

        booked_by = self.booked_by.to_dict()

        booked_at: None | str
        if isinstance(self.booked_at, datetime.datetime):
            booked_at = self.booked_at.isoformat()
        else:
            booked_at = self.booked_at

        held = self.held

        previous_effective_on: None | str
        if isinstance(self.previous_effective_on, datetime.date):
            previous_effective_on = self.previous_effective_on.isoformat()
        else:
            previous_effective_on = self.previous_effective_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "serviceType": service_type,
            "serviceId": service_id,
            "trunkId": trunk_id,
            "from": from_,
            "to": to,
            "effectiveOn": effective_on,
            "bookedBy": booked_by,
            "bookedAt": booked_at,
            "held": held,
            "previousEffectiveOn": previous_effective_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booked_change_booked_by import BookedChangeBookedBy # noqa: PLC0415
        from ..models.booked_change_side import BookedChangeSide # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_booked_change_kind(d.pop("kind"))




        service_type = check_booked_change_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        def _parse_trunk_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_id_type_0 = UUID(data)



                return trunk_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        trunk_id = _parse_trunk_id(d.pop("trunkId"))


        from_ = BookedChangeSide.from_dict(d.pop("from"))




        to = BookedChangeSide.from_dict(d.pop("to"))




        effective_on = datetime.date.fromisoformat(d.pop("effectiveOn"))




        booked_by = BookedChangeBookedBy.from_dict(d.pop("bookedBy"))




        def _parse_booked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                booked_at_type_0 = datetime.datetime.fromisoformat(data)



                return booked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        booked_at = _parse_booked_at(d.pop("bookedAt"))


        held = d.pop("held")

        def _parse_previous_effective_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_effective_on_type_0 = datetime.date.fromisoformat(data)



                return previous_effective_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        previous_effective_on = _parse_previous_effective_on(d.pop("previousEffectiveOn"))


        webhook_booked_change_rescheduled_event_data = cls(
            id=id,
            kind=kind,
            service_type=service_type,
            service_id=service_id,
            trunk_id=trunk_id,
            from_=from_,
            to=to,
            effective_on=effective_on,
            booked_by=booked_by,
            booked_at=booked_at,
            held=held,
            previous_effective_on=previous_effective_on,
        )


        webhook_booked_change_rescheduled_event_data.additional_properties = d
        return webhook_booked_change_rescheduled_event_data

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
