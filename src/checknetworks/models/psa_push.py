from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.psa_push_document_type import check_psa_push_document_type
from ..models.psa_push_document_type import PsaPushDocumentType
from ..models.psa_push_state import check_psa_push_state
from ..models.psa_push_state import PsaPushState
from ..models.psa_push_who_bills import check_psa_push_who_bills
from ..models.psa_push_who_bills import PsaPushWhoBills
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PsaPush")



@_attrs_define
class PsaPush:
    """ One set of charges, invoice or credit note sent to your PSA, and what became of it.

        Attributes:
            id (UUID | Unset): The push's ID. Retry a failed one with Retry PSA Push. Example:
                3f0c2a8e-7b1d-4c5e-9a2f-6d8b1e0c4a77.
            end_user (None | str | Unset): The end user's number. Example: SA123456.
            end_user_name (None | str | Unset):  Example: Acme Pty Ltd.
            document_type (PsaPushDocumentType | Unset): `charges`: a bill run's charges for an end user your PSA bills, for
                your PSA to put on its own invoice. We issue no invoice of ours for
                them. A credit, such as for a service stopped part way through a month
                already charged, is a negative line on the next month's charges.
                `invoice`: a copy of an invoice we sent the end user. `creditNote`: a
                copy of a credit note against one, as negative lines.
            document_number (str | Unset): Our invoice's or credit note's number. For `charges`, our reference
                for them, which starts `PSA-`. Your PSA keeps it as an external
                reference; it is not an invoice number.
                 Example: ACME-0001.
            who_bills (PsaPushWhoBills | Unset): The choice it was sent under. `psa`: your PSA invoices the end user,
                and we issue them no invoice of ours. `us`: we invoice them and your
                PSA gets a copy.
            state (PsaPushState | Unset): `pending`: waiting to be sent. `sent`: your PSA has it. `failed`:
                your PSA or the mapping refused it, and `reason` says why.
                `skipped`: not sent, as the PSA was disconnected first.
            reason (None | str | Unset): Why it failed or was not sent. Example: No PSA item is chosen for "NBN 100", and
                there is no default..
            attempts (int | Unset): How many times it was sent to your PSA.
            remote_ids (list[str] | Unset): Your PSA's own IDs for what it made.
            sent_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
            total_inc_gst (None | str | Unset): The document's total with GST, as the document has it: the charges' or
                the invoice's new charges, or the credit note's total. Null for a push
                made before this was kept and whose document is gone.
                 Example: 110.00.
            last_attempted_at (datetime.datetime | None | Unset): When it was last sent to your PSA, whether it went or
                failed. Null until the first try.
            remote_url (None | str | Unset): A link to the document in your PSA, where your PSA gives one. Null otherwise.
     """

    id: UUID | Unset = UNSET
    end_user: None | str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    document_type: PsaPushDocumentType | Unset = UNSET
    document_number: str | Unset = UNSET
    who_bills: PsaPushWhoBills | Unset = UNSET
    state: PsaPushState | Unset = UNSET
    reason: None | str | Unset = UNSET
    attempts: int | Unset = UNSET
    remote_ids: list[str] | Unset = UNSET
    sent_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    total_inc_gst: None | str | Unset = UNSET
    last_attempted_at: datetime.datetime | None | Unset = UNSET
    remote_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type


        document_number = self.document_number

        who_bills: str | Unset = UNSET
        if not isinstance(self.who_bills, Unset):
            who_bills = self.who_bills


        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        attempts = self.attempts

        remote_ids: list[str] | Unset = UNSET
        if not isinstance(self.remote_ids, Unset):
            remote_ids = self.remote_ids



        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        total_inc_gst: None | str | Unset
        if isinstance(self.total_inc_gst, Unset):
            total_inc_gst = UNSET
        else:
            total_inc_gst = self.total_inc_gst

        last_attempted_at: None | str | Unset
        if isinstance(self.last_attempted_at, Unset):
            last_attempted_at = UNSET
        elif isinstance(self.last_attempted_at, datetime.datetime):
            last_attempted_at = self.last_attempted_at.isoformat()
        else:
            last_attempted_at = self.last_attempted_at

        remote_url: None | str | Unset
        if isinstance(self.remote_url, Unset):
            remote_url = UNSET
        else:
            remote_url = self.remote_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if document_number is not UNSET:
            field_dict["documentNumber"] = document_number
        if who_bills is not UNSET:
            field_dict["whoBills"] = who_bills
        if state is not UNSET:
            field_dict["state"] = state
        if reason is not UNSET:
            field_dict["reason"] = reason
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if remote_ids is not UNSET:
            field_dict["remoteIds"] = remote_ids
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if last_attempted_at is not UNSET:
            field_dict["lastAttemptedAt"] = last_attempted_at
        if remote_url is not UNSET:
            field_dict["remoteUrl"] = remote_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        _document_type = d.pop("documentType", UNSET)
        document_type: PsaPushDocumentType | Unset
        if isinstance(_document_type,  Unset):
            document_type = UNSET
        else:
            document_type = check_psa_push_document_type(_document_type)




        document_number = d.pop("documentNumber", UNSET)

        _who_bills = d.pop("whoBills", UNSET)
        who_bills: PsaPushWhoBills | Unset
        if isinstance(_who_bills,  Unset):
            who_bills = UNSET
        else:
            who_bills = check_psa_push_who_bills(_who_bills)




        _state = d.pop("state", UNSET)
        state: PsaPushState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_psa_push_state(_state)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        attempts = d.pop("attempts", UNSET)

        remote_ids = cast(list[str], d.pop("remoteIds", UNSET))


        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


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


        def _parse_total_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_inc_gst = _parse_total_inc_gst(d.pop("totalIncGst", UNSET))


        def _parse_last_attempted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempted_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_attempted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_attempted_at = _parse_last_attempted_at(d.pop("lastAttemptedAt", UNSET))


        def _parse_remote_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remote_url = _parse_remote_url(d.pop("remoteUrl", UNSET))


        psa_push = cls(
            id=id,
            end_user=end_user,
            end_user_name=end_user_name,
            document_type=document_type,
            document_number=document_number,
            who_bills=who_bills,
            state=state,
            reason=reason,
            attempts=attempts,
            remote_ids=remote_ids,
            sent_at=sent_at,
            updated_at=updated_at,
            total_inc_gst=total_inc_gst,
            last_attempted_at=last_attempted_at,
            remote_url=remote_url,
        )


        psa_push.additional_properties = d
        return psa_push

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
