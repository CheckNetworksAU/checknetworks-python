from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_safety_reversal_status import check_end_user_safety_reversal_status
from ..models.end_user_safety_reversal_status import EndUserSafetyReversalStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserSafetyReversal")



@_attrs_define
class EndUserSafetyReversal:
    """ Your urgent request that we restore an affected person's services (F2025L00664, s13(3) to (5)).

        Attributes:
            id (UUID):
            status (EndUserSafetyReversalStatus): `open` while we work on it. `restored` when their services are back.
                `equivalent_offered` when restoring wasn't practical and we offered another service. `not_permitted` when
                another law stops us.
            ticket (None | str): The Urgent ticket opened for it. Reply there with anything we need.
            requested_at (datetime.datetime):
            restored_at (datetime.datetime | None): When we last restored any of their services for this request.
            equivalent_service (None | str): The service we offered instead, and its terms.
            not_restored_reason (None | str): The law that stops us restoring it.
            closed_at (datetime.datetime | None):
     """

    id: UUID
    status: EndUserSafetyReversalStatus
    ticket: None | str
    requested_at: datetime.datetime
    restored_at: datetime.datetime | None
    equivalent_service: None | str
    not_restored_reason: None | str
    closed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        ticket: None | str
        ticket = self.ticket

        requested_at = self.requested_at.isoformat()

        restored_at: None | str
        if isinstance(self.restored_at, datetime.datetime):
            restored_at = self.restored_at.isoformat()
        else:
            restored_at = self.restored_at

        equivalent_service: None | str
        equivalent_service = self.equivalent_service

        not_restored_reason: None | str
        not_restored_reason = self.not_restored_reason

        closed_at: None | str
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "ticket": ticket,
            "requestedAt": requested_at,
            "restoredAt": restored_at,
            "equivalentService": equivalent_service,
            "notRestoredReason": not_restored_reason,
            "closedAt": closed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_end_user_safety_reversal_status(d.pop("status"))




        def _parse_ticket(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ticket = _parse_ticket(d.pop("ticket"))


        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        def _parse_restored_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                restored_at_type_0 = datetime.datetime.fromisoformat(data)



                return restored_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        restored_at = _parse_restored_at(d.pop("restoredAt"))


        def _parse_equivalent_service(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        equivalent_service = _parse_equivalent_service(d.pop("equivalentService"))


        def _parse_not_restored_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        not_restored_reason = _parse_not_restored_reason(d.pop("notRestoredReason"))


        def _parse_closed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        closed_at = _parse_closed_at(d.pop("closedAt"))


        end_user_safety_reversal = cls(
            id=id,
            status=status,
            ticket=ticket,
            requested_at=requested_at,
            restored_at=restored_at,
            equivalent_service=equivalent_service,
            not_restored_reason=not_restored_reason,
            closed_at=closed_at,
        )


        end_user_safety_reversal.additional_properties = d
        return end_user_safety_reversal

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
