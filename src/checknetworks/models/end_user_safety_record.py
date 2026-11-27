from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_safety_record_agreed_communication_method_type_1 import check_end_user_safety_record_agreed_communication_method_type_1
from ..models.end_user_safety_record_agreed_communication_method_type_1 import EndUserSafetyRecordAgreedCommunicationMethodType1
from ..models.end_user_safety_record_agreed_communication_method_type_2_type_1 import check_end_user_safety_record_agreed_communication_method_type_2_type_1
from ..models.end_user_safety_record_agreed_communication_method_type_2_type_1 import EndUserSafetyRecordAgreedCommunicationMethodType2Type1
from ..models.end_user_safety_record_agreed_communication_method_type_3_type_1 import check_end_user_safety_record_agreed_communication_method_type_3_type_1
from ..models.end_user_safety_record_agreed_communication_method_type_3_type_1 import EndUserSafetyRecordAgreedCommunicationMethodType3Type1
from ..models.end_user_safety_record_bill_delivery_type_1 import check_end_user_safety_record_bill_delivery_type_1
from ..models.end_user_safety_record_bill_delivery_type_1 import EndUserSafetyRecordBillDeliveryType1
from ..models.end_user_safety_record_bill_delivery_type_2_type_1 import check_end_user_safety_record_bill_delivery_type_2_type_1
from ..models.end_user_safety_record_bill_delivery_type_2_type_1 import EndUserSafetyRecordBillDeliveryType2Type1
from ..models.end_user_safety_record_bill_delivery_type_3_type_1 import check_end_user_safety_record_bill_delivery_type_3_type_1
from ..models.end_user_safety_record_bill_delivery_type_3_type_1 import EndUserSafetyRecordBillDeliveryType3Type1
from ..models.end_user_safety_record_identified_reason import check_end_user_safety_record_identified_reason
from ..models.end_user_safety_record_identified_reason import EndUserSafetyRecordIdentifiedReason
from ..models.end_user_safety_record_status import check_end_user_safety_record_status
from ..models.end_user_safety_record_status import EndUserSafetyRecordStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="EndUserSafetyRecord")



@_attrs_define
class EndUserSafetyRecord:
    """ A family violence safety record on an end user (F2025L00664). Legal
    obligations attach to this data. See the End users safety help page. While
    a record is active with `suppressContactDisclosure`, the end user's
    contacts are masked on every other read. The record's own safe contacts
    are the safe number, email and postal address. They are masked on every
    read of the record, this one included. `safeContactNumber`,
    `safeContactEmail` and `safePostalAddress` are always null here.
    `safeContactsMasked` says whether any is recorded. Only
    `POST /end-users/{endUser}/safety-records/{recordId}/safe-contacts/reveal`
    returns them.

        Attributes:
            id (UUID): The record's public id.
            status (EndUserSafetyRecordStatus):
            identified_reason (EndUserSafetyRecordIdentifiedReason):
            suppress_contact_disclosure (bool):
            safe_contacts_masked (bool): Whether the record holds a safe number, safe email or safe postal address. They are
                masked on this read. The safe-contacts reveal returns them, and we audit it.
            agreed_communication_method (EndUserSafetyRecordAgreedCommunicationMethodType1 |
                EndUserSafetyRecordAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordAgreedCommunicationMethodType3Type1
                | None | Unset):
            agreed_communication_time (None | str | Unset):
            safe_contact_number (None | str | Unset): Always null here, because it is masked. Read it with the safe-contacts
                reveal. Write it on the record's create or update. Left out of an update, it is kept.
            safe_contact_email (None | str | Unset): Always null here, because it is masked. Read it with the safe-contacts
                reveal. Write it on the record's create or update. Left out of an update, it is kept.
            safe_postal_address (EndUserAddress | None | Unset): Where their bills are posted under `safe_post`, never the
                end user's own address. Always null here, because it is masked, as the safe number and email are. Read it with
                the safe-contacts reveal.
            bill_delivery (EndUserSafetyRecordBillDeliveryType1 | EndUserSafetyRecordBillDeliveryType2Type1 |
                EndUserSafetyRecordBillDeliveryType3Type1 | None | Unset): How the end user wants their bills while the record
                is active. `safe_email` emails bills and billing notices to `safeContactEmail` only. `safe_post` sends none and
                alerts you to post them to `safePostalAddress`. `portal_only` sends none, and they read their bills in the
                portal. `none` sends no bills or billing notices. When it is null, bills follow `agreedCommunicationMethod`.
            bill_delivery_note (None | str | Unset): Anything more about how they want their bills.
            bill_delivery_request (None | str | Unset): The same as `billDeliveryNote`. Deprecated. Read `billDelivery` and
                `billDeliveryNote`.
            notes (None | str | Unset):
            identified_at (datetime.datetime | None | Unset):
            identified_by (None | str | Unset): The portal user who raised it. Null when raised by API. The audit log names
                the key.
            safety_confirmed_at (datetime.datetime | None | Unset):
            support_advised_at (datetime.datetime | None | Unset):
            support_advised_by (None | str | Unset):
            further_support_requested (bool | None | Unset):
            closed_at (datetime.datetime | None | Unset):
            closed_by (None | str | Unset):
            retention_expires_at (datetime.datetime | None | Unset): Set when the record closes. It is the earliest the
                record may be disposed of.
     """

    id: UUID
    status: EndUserSafetyRecordStatus
    identified_reason: EndUserSafetyRecordIdentifiedReason
    suppress_contact_disclosure: bool
    safe_contacts_masked: bool
    agreed_communication_method: EndUserSafetyRecordAgreedCommunicationMethodType1 | EndUserSafetyRecordAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordAgreedCommunicationMethodType3Type1 | None | Unset = UNSET
    agreed_communication_time: None | str | Unset = UNSET
    safe_contact_number: None | str | Unset = UNSET
    safe_contact_email: None | str | Unset = UNSET
    safe_postal_address: EndUserAddress | None | Unset = UNSET
    bill_delivery: EndUserSafetyRecordBillDeliveryType1 | EndUserSafetyRecordBillDeliveryType2Type1 | EndUserSafetyRecordBillDeliveryType3Type1 | None | Unset = UNSET
    bill_delivery_note: None | str | Unset = UNSET
    bill_delivery_request: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    identified_at: datetime.datetime | None | Unset = UNSET
    identified_by: None | str | Unset = UNSET
    safety_confirmed_at: datetime.datetime | None | Unset = UNSET
    support_advised_at: datetime.datetime | None | Unset = UNSET
    support_advised_by: None | str | Unset = UNSET
    further_support_requested: bool | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    closed_by: None | str | Unset = UNSET
    retention_expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        id = str(self.id)

        status: str = self.status

        identified_reason: str = self.identified_reason

        suppress_contact_disclosure = self.suppress_contact_disclosure

        safe_contacts_masked = self.safe_contacts_masked

        agreed_communication_method: None | str | Unset
        if isinstance(self.agreed_communication_method, Unset):
            agreed_communication_method = UNSET
        elif isinstance(self.agreed_communication_method, str):
            agreed_communication_method = self.agreed_communication_method
        elif isinstance(self.agreed_communication_method, str):
            agreed_communication_method = self.agreed_communication_method
        elif isinstance(self.agreed_communication_method, str):
            agreed_communication_method = self.agreed_communication_method
        else:
            agreed_communication_method = self.agreed_communication_method

        agreed_communication_time: None | str | Unset
        if isinstance(self.agreed_communication_time, Unset):
            agreed_communication_time = UNSET
        else:
            agreed_communication_time = self.agreed_communication_time

        safe_contact_number: None | str | Unset
        if isinstance(self.safe_contact_number, Unset):
            safe_contact_number = UNSET
        else:
            safe_contact_number = self.safe_contact_number

        safe_contact_email: None | str | Unset
        if isinstance(self.safe_contact_email, Unset):
            safe_contact_email = UNSET
        else:
            safe_contact_email = self.safe_contact_email

        safe_postal_address: dict[str, Any] | None | Unset
        if isinstance(self.safe_postal_address, Unset):
            safe_postal_address = UNSET
        elif isinstance(self.safe_postal_address, EndUserAddress):
            safe_postal_address = self.safe_postal_address.to_dict()
        else:
            safe_postal_address = self.safe_postal_address

        bill_delivery: None | str | Unset
        if isinstance(self.bill_delivery, Unset):
            bill_delivery = UNSET
        elif isinstance(self.bill_delivery, str):
            bill_delivery = self.bill_delivery
        elif isinstance(self.bill_delivery, str):
            bill_delivery = self.bill_delivery
        elif isinstance(self.bill_delivery, str):
            bill_delivery = self.bill_delivery
        else:
            bill_delivery = self.bill_delivery

        bill_delivery_note: None | str | Unset
        if isinstance(self.bill_delivery_note, Unset):
            bill_delivery_note = UNSET
        else:
            bill_delivery_note = self.bill_delivery_note

        bill_delivery_request: None | str | Unset
        if isinstance(self.bill_delivery_request, Unset):
            bill_delivery_request = UNSET
        else:
            bill_delivery_request = self.bill_delivery_request

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        identified_at: None | str | Unset
        if isinstance(self.identified_at, Unset):
            identified_at = UNSET
        elif isinstance(self.identified_at, datetime.datetime):
            identified_at = self.identified_at.isoformat()
        else:
            identified_at = self.identified_at

        identified_by: None | str | Unset
        if isinstance(self.identified_by, Unset):
            identified_by = UNSET
        else:
            identified_by = self.identified_by

        safety_confirmed_at: None | str | Unset
        if isinstance(self.safety_confirmed_at, Unset):
            safety_confirmed_at = UNSET
        elif isinstance(self.safety_confirmed_at, datetime.datetime):
            safety_confirmed_at = self.safety_confirmed_at.isoformat()
        else:
            safety_confirmed_at = self.safety_confirmed_at

        support_advised_at: None | str | Unset
        if isinstance(self.support_advised_at, Unset):
            support_advised_at = UNSET
        elif isinstance(self.support_advised_at, datetime.datetime):
            support_advised_at = self.support_advised_at.isoformat()
        else:
            support_advised_at = self.support_advised_at

        support_advised_by: None | str | Unset
        if isinstance(self.support_advised_by, Unset):
            support_advised_by = UNSET
        else:
            support_advised_by = self.support_advised_by

        further_support_requested: bool | None | Unset
        if isinstance(self.further_support_requested, Unset):
            further_support_requested = UNSET
        else:
            further_support_requested = self.further_support_requested

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        closed_by: None | str | Unset
        if isinstance(self.closed_by, Unset):
            closed_by = UNSET
        else:
            closed_by = self.closed_by

        retention_expires_at: None | str | Unset
        if isinstance(self.retention_expires_at, Unset):
            retention_expires_at = UNSET
        elif isinstance(self.retention_expires_at, datetime.datetime):
            retention_expires_at = self.retention_expires_at.isoformat()
        else:
            retention_expires_at = self.retention_expires_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "identifiedReason": identified_reason,
            "suppressContactDisclosure": suppress_contact_disclosure,
            "safeContactsMasked": safe_contacts_masked,
        })
        if agreed_communication_method is not UNSET:
            field_dict["agreedCommunicationMethod"] = agreed_communication_method
        if agreed_communication_time is not UNSET:
            field_dict["agreedCommunicationTime"] = agreed_communication_time
        if safe_contact_number is not UNSET:
            field_dict["safeContactNumber"] = safe_contact_number
        if safe_contact_email is not UNSET:
            field_dict["safeContactEmail"] = safe_contact_email
        if safe_postal_address is not UNSET:
            field_dict["safePostalAddress"] = safe_postal_address
        if bill_delivery is not UNSET:
            field_dict["billDelivery"] = bill_delivery
        if bill_delivery_note is not UNSET:
            field_dict["billDeliveryNote"] = bill_delivery_note
        if bill_delivery_request is not UNSET:
            field_dict["billDeliveryRequest"] = bill_delivery_request
        if notes is not UNSET:
            field_dict["notes"] = notes
        if identified_at is not UNSET:
            field_dict["identifiedAt"] = identified_at
        if identified_by is not UNSET:
            field_dict["identifiedBy"] = identified_by
        if safety_confirmed_at is not UNSET:
            field_dict["safetyConfirmedAt"] = safety_confirmed_at
        if support_advised_at is not UNSET:
            field_dict["supportAdvisedAt"] = support_advised_at
        if support_advised_by is not UNSET:
            field_dict["supportAdvisedBy"] = support_advised_by
        if further_support_requested is not UNSET:
            field_dict["furtherSupportRequested"] = further_support_requested
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if closed_by is not UNSET:
            field_dict["closedBy"] = closed_by
        if retention_expires_at is not UNSET:
            field_dict["retentionExpiresAt"] = retention_expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_end_user_safety_record_status(d.pop("status"))




        identified_reason = check_end_user_safety_record_identified_reason(d.pop("identifiedReason"))




        suppress_contact_disclosure = d.pop("suppressContactDisclosure")

        safe_contacts_masked = d.pop("safeContactsMasked")

        def _parse_agreed_communication_method(data: object) -> EndUserSafetyRecordAgreedCommunicationMethodType1 | EndUserSafetyRecordAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordAgreedCommunicationMethodType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_1 = check_end_user_safety_record_agreed_communication_method_type_1(data)



                return agreed_communication_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_2_type_1 = check_end_user_safety_record_agreed_communication_method_type_2_type_1(data)



                return agreed_communication_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_3_type_1 = check_end_user_safety_record_agreed_communication_method_type_3_type_1(data)



                return agreed_communication_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordAgreedCommunicationMethodType1 | EndUserSafetyRecordAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordAgreedCommunicationMethodType3Type1 | None | Unset, data)

        agreed_communication_method = _parse_agreed_communication_method(d.pop("agreedCommunicationMethod", UNSET))


        def _parse_agreed_communication_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_communication_time = _parse_agreed_communication_time(d.pop("agreedCommunicationTime", UNSET))


        def _parse_safe_contact_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        safe_contact_number = _parse_safe_contact_number(d.pop("safeContactNumber", UNSET))


        def _parse_safe_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        safe_contact_email = _parse_safe_contact_email(d.pop("safeContactEmail", UNSET))


        def _parse_safe_postal_address(data: object) -> EndUserAddress | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                safe_postal_address_type_0 = EndUserAddress.from_dict(data)



                return safe_postal_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAddress | None | Unset, data)

        safe_postal_address = _parse_safe_postal_address(d.pop("safePostalAddress", UNSET))


        def _parse_bill_delivery(data: object) -> EndUserSafetyRecordBillDeliveryType1 | EndUserSafetyRecordBillDeliveryType2Type1 | EndUserSafetyRecordBillDeliveryType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_1 = check_end_user_safety_record_bill_delivery_type_1(data)



                return bill_delivery_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_2_type_1 = check_end_user_safety_record_bill_delivery_type_2_type_1(data)



                return bill_delivery_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_3_type_1 = check_end_user_safety_record_bill_delivery_type_3_type_1(data)



                return bill_delivery_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordBillDeliveryType1 | EndUserSafetyRecordBillDeliveryType2Type1 | EndUserSafetyRecordBillDeliveryType3Type1 | None | Unset, data)

        bill_delivery = _parse_bill_delivery(d.pop("billDelivery", UNSET))


        def _parse_bill_delivery_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_delivery_note = _parse_bill_delivery_note(d.pop("billDeliveryNote", UNSET))


        def _parse_bill_delivery_request(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_delivery_request = _parse_bill_delivery_request(d.pop("billDeliveryRequest", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_identified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identified_at_type_0 = datetime.datetime.fromisoformat(data)



                return identified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        identified_at = _parse_identified_at(d.pop("identifiedAt", UNSET))


        def _parse_identified_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        identified_by = _parse_identified_by(d.pop("identifiedBy", UNSET))


        def _parse_safety_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                safety_confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return safety_confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        safety_confirmed_at = _parse_safety_confirmed_at(d.pop("safetyConfirmedAt", UNSET))


        def _parse_support_advised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_advised_at_type_0 = datetime.datetime.fromisoformat(data)



                return support_advised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        support_advised_at = _parse_support_advised_at(d.pop("supportAdvisedAt", UNSET))


        def _parse_support_advised_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_advised_by = _parse_support_advised_by(d.pop("supportAdvisedBy", UNSET))


        def _parse_further_support_requested(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        further_support_requested = _parse_further_support_requested(d.pop("furtherSupportRequested", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_closed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        closed_by = _parse_closed_by(d.pop("closedBy", UNSET))


        def _parse_retention_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retention_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return retention_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retention_expires_at = _parse_retention_expires_at(d.pop("retentionExpiresAt", UNSET))


        end_user_safety_record = cls(
            id=id,
            status=status,
            identified_reason=identified_reason,
            suppress_contact_disclosure=suppress_contact_disclosure,
            safe_contacts_masked=safe_contacts_masked,
            agreed_communication_method=agreed_communication_method,
            agreed_communication_time=agreed_communication_time,
            safe_contact_number=safe_contact_number,
            safe_contact_email=safe_contact_email,
            safe_postal_address=safe_postal_address,
            bill_delivery=bill_delivery,
            bill_delivery_note=bill_delivery_note,
            bill_delivery_request=bill_delivery_request,
            notes=notes,
            identified_at=identified_at,
            identified_by=identified_by,
            safety_confirmed_at=safety_confirmed_at,
            support_advised_at=support_advised_at,
            support_advised_by=support_advised_by,
            further_support_requested=further_support_requested,
            closed_at=closed_at,
            closed_by=closed_by,
            retention_expires_at=retention_expires_at,
        )


        end_user_safety_record.additional_properties = d
        return end_user_safety_record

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
