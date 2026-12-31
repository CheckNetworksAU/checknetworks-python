from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.caller_id_authorisation_status import CallerIdAuthorisationStatus
from ..models.caller_id_authorisation_status import check_caller_id_authorisation_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.caller_id_authorisation_evidence import CallerIdAuthorisationEvidence





T = TypeVar("T", bound="CallerIdAuthorisation")



@_attrs_define
class CallerIdAuthorisation:
    """ 
        Attributes:
            id (UUID): The request's public id. Example: 2e8b4c17-9f3a-4d60-8b1e-7c5a2f9d0e63.
            number (str): The number asked for, E.164 digits without the `+`. Example: 61299990000.
            status (CallerIdAuthorisationStatus): `pending` until we decide it. `approved` means you can set the number as a
                trunk's default caller ID. `rejected` means you cannot, and `decisionNote` says why. `cancelled` means you
                withdrew the request. `revoked` means an approval we withdrew because your right to use the number could not be
                confirmed again; `decisionNote` says why.
            reason (None | str | Unset): Why you want to present the number, as you sent it.
            requested_at (datetime.datetime | None | Unset):
            decided_at (datetime.datetime | None | Unset): When it was approved, rejected, cancelled or revoked. Null while
                pending.
            decision_note (None | str | Unset): Why a rejected request was refused, or an approval revoked. Null otherwise.
            evidence (CallerIdAuthorisationEvidence | Unset): The proof sent with the request. The file itself is never
                returned. Both fields are null on a request made before 21 November 2026.
     """

    id: UUID
    number: str
    status: CallerIdAuthorisationStatus
    reason: None | str | Unset = UNSET
    requested_at: datetime.datetime | None | Unset = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    decision_note: None | str | Unset = UNSET
    evidence: CallerIdAuthorisationEvidence | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.caller_id_authorisation_evidence import CallerIdAuthorisationEvidence # noqa: PLC0415
        id = str(self.id)

        number = self.number

        status: str = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        requested_at: None | str | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        elif isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        decision_note: None | str | Unset
        if isinstance(self.decision_note, Unset):
            decision_note = UNSET
        else:
            decision_note = self.decision_note

        evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "number": number,
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at
        if decision_note is not UNSET:
            field_dict["decisionNote"] = decision_note
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caller_id_authorisation_evidence import CallerIdAuthorisationEvidence # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        number = d.pop("number")

        status = check_caller_id_authorisation_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requestedAt", UNSET))


        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))


        def _parse_decision_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        decision_note = _parse_decision_note(d.pop("decisionNote", UNSET))


        _evidence = d.pop("evidence", UNSET)
        evidence: CallerIdAuthorisationEvidence | Unset
        if isinstance(_evidence,  Unset):
            evidence = UNSET
        else:
            evidence = CallerIdAuthorisationEvidence.from_dict(_evidence)




        caller_id_authorisation = cls(
            id=id,
            number=number,
            status=status,
            reason=reason,
            requested_at=requested_at,
            decided_at=decided_at,
            decision_note=decision_note,
            evidence=evidence,
        )


        caller_id_authorisation.additional_properties = d
        return caller_id_authorisation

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
