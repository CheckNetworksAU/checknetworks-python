from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_reversal_reason import check_port_reversal_reason
from ..models.port_reversal_reason import PortReversalReason
from ..models.port_reversal_status import check_port_reversal_status
from ..models.port_reversal_status import PortReversalStatus
from typing import cast
import datetime






T = TypeVar("T", bound="PortReversal")



@_attrs_define
class PortReversal:
    """ A completed port being reversed, so its numbers go back to where they were. The authorisation file is kept privately
    with us and never served back.

        Attributes:
            status (PortReversalStatus): Where it stands:

                - `requested`: we have the request and are checking it.
                - `sent`: we sent it to the other provider and are waiting for them.
                - `completed`: the numbers have gone back.
                - `refused`: it will not happen. `refusedReason` says why. You can ask again.

                A number moving between two of our clients goes from `requested` to
                `completed` with no `sent`.
            reason (PortReversalReason): Why the port is being reversed.
            details (None | str): What was added to the reason, or null.
            authorised_on (datetime.date | None): The day the customer authorised the reversal, or null when we raised it
                without one.
            file_name (None | str): The name of the authorisation file, or null when we raised it without one. Example:
                reversal-authorisation.pdf.
            requested_at (datetime.datetime): When it was asked for.
            sent_at (datetime.datetime | None): When we sent it to the other provider, or null.
            completed_at (datetime.datetime | None): When the numbers went back, or null.
            refused_at (datetime.datetime | None): When it was refused, or null.
            refused_reason (None | str): Why it was refused, or null.
     """

    status: PortReversalStatus
    reason: PortReversalReason
    details: None | str
    authorised_on: datetime.date | None
    file_name: None | str
    requested_at: datetime.datetime
    sent_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    refused_at: datetime.datetime | None
    refused_reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        reason: str = self.reason

        details: None | str
        details = self.details

        authorised_on: None | str
        if isinstance(self.authorised_on, datetime.date):
            authorised_on = self.authorised_on.isoformat()
        else:
            authorised_on = self.authorised_on

        file_name: None | str
        file_name = self.file_name

        requested_at = self.requested_at.isoformat()

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        refused_at: None | str
        if isinstance(self.refused_at, datetime.datetime):
            refused_at = self.refused_at.isoformat()
        else:
            refused_at = self.refused_at

        refused_reason: None | str
        refused_reason = self.refused_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "reason": reason,
            "details": details,
            "authorisedOn": authorised_on,
            "fileName": file_name,
            "requestedAt": requested_at,
            "sentAt": sent_at,
            "completedAt": completed_at,
            "refusedAt": refused_at,
            "refusedReason": refused_reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_port_reversal_status(d.pop("status"))




        reason = check_port_reversal_reason(d.pop("reason"))




        def _parse_details(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        details = _parse_details(d.pop("details"))


        def _parse_authorised_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authorised_on_type_0 = datetime.date.fromisoformat(data)



                return authorised_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        authorised_on = _parse_authorised_on(d.pop("authorisedOn"))


        def _parse_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        file_name = _parse_file_name(d.pop("fileName"))


        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sentAt"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


        def _parse_refused_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refused_at_type_0 = datetime.datetime.fromisoformat(data)



                return refused_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        refused_at = _parse_refused_at(d.pop("refusedAt"))


        def _parse_refused_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        refused_reason = _parse_refused_reason(d.pop("refusedReason"))


        port_reversal = cls(
            status=status,
            reason=reason,
            details=details,
            authorised_on=authorised_on,
            file_name=file_name,
            requested_at=requested_at,
            sent_at=sent_at,
            completed_at=completed_at,
            refused_at=refused_at,
            refused_reason=refused_reason,
        )


        port_reversal.additional_properties = d
        return port_reversal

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
