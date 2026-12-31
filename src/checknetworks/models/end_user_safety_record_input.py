from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_safety_record_input_affected_person_is_type_1 import check_end_user_safety_record_input_affected_person_is_type_1
from ..models.end_user_safety_record_input_affected_person_is_type_1 import EndUserSafetyRecordInputAffectedPersonIsType1
from ..models.end_user_safety_record_input_affected_person_is_type_2_type_1 import check_end_user_safety_record_input_affected_person_is_type_2_type_1
from ..models.end_user_safety_record_input_affected_person_is_type_2_type_1 import EndUserSafetyRecordInputAffectedPersonIsType2Type1
from ..models.end_user_safety_record_input_affected_person_is_type_3_type_1 import check_end_user_safety_record_input_affected_person_is_type_3_type_1
from ..models.end_user_safety_record_input_affected_person_is_type_3_type_1 import EndUserSafetyRecordInputAffectedPersonIsType3Type1
from ..models.end_user_safety_record_input_agreed_communication_method_type_1 import check_end_user_safety_record_input_agreed_communication_method_type_1
from ..models.end_user_safety_record_input_agreed_communication_method_type_1 import EndUserSafetyRecordInputAgreedCommunicationMethodType1
from ..models.end_user_safety_record_input_agreed_communication_method_type_2_type_1 import check_end_user_safety_record_input_agreed_communication_method_type_2_type_1
from ..models.end_user_safety_record_input_agreed_communication_method_type_2_type_1 import EndUserSafetyRecordInputAgreedCommunicationMethodType2Type1
from ..models.end_user_safety_record_input_agreed_communication_method_type_3_type_1 import check_end_user_safety_record_input_agreed_communication_method_type_3_type_1
from ..models.end_user_safety_record_input_agreed_communication_method_type_3_type_1 import EndUserSafetyRecordInputAgreedCommunicationMethodType3Type1
from ..models.end_user_safety_record_input_bill_delivery_type_1 import check_end_user_safety_record_input_bill_delivery_type_1
from ..models.end_user_safety_record_input_bill_delivery_type_1 import EndUserSafetyRecordInputBillDeliveryType1
from ..models.end_user_safety_record_input_bill_delivery_type_2_type_1 import check_end_user_safety_record_input_bill_delivery_type_2_type_1
from ..models.end_user_safety_record_input_bill_delivery_type_2_type_1 import EndUserSafetyRecordInputBillDeliveryType2Type1
from ..models.end_user_safety_record_input_bill_delivery_type_3_type_1 import check_end_user_safety_record_input_bill_delivery_type_3_type_1
from ..models.end_user_safety_record_input_bill_delivery_type_3_type_1 import EndUserSafetyRecordInputBillDeliveryType3Type1
from ..models.end_user_safety_record_input_identified_reason import check_end_user_safety_record_input_identified_reason
from ..models.end_user_safety_record_input_identified_reason import EndUserSafetyRecordInputIdentifiedReason
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="EndUserSafetyRecordInput")



@_attrs_define
class EndUserSafetyRecordInput:
    """ A safety record's own fields, with the portal's rules. On a change, a field you leave out stays as it is.

        Attributes:
            identified_reason (EndUserSafetyRecordInputIdentifiedReason | Unset): Required when raising a record.
            affected_person_is (EndUserSafetyRecordInputAffectedPersonIsType1 |
                EndUserSafetyRecordInputAffectedPersonIsType2Type1 | EndUserSafetyRecordInputAffectedPersonIsType3Type1 | None |
                Unset): Whether the affected person is the customer, who holds the account, or someone else using the service.
            affected_login (None | Unset | UUID): The affected person's own login, by its `id`. It must be one of this end
                user's logins, or the call answers 422. Null hides their details from every login on the end user.
            agreed_communication_method (EndUserSafetyRecordInputAgreedCommunicationMethodType1 |
                EndUserSafetyRecordInputAgreedCommunicationMethodType2Type1 |
                EndUserSafetyRecordInputAgreedCommunicationMethodType3Type1 | None | Unset):
            agreed_communication_time (None | str | Unset):
            suppress_contact_disclosure (bool | Unset):  Default: True.
            safe_contact_number (None | str | Unset): We store it encrypted and mask it on every read. On a change, leaving
                it out keeps it and null clears it.
            safe_contact_email (None | str | Unset): We store it encrypted and mask it on every read. On a change, leaving
                it out keeps it and null clears it.
            safe_postal_address (EndUserAddress | None | Unset): Where their bills are posted under `safe_post`. A PO Box is
                fine. Null clears it. We refuse `safe_post` with no safe postal address on the record. That is a 422 on
                `safePostalAddress`.
            bill_delivery (EndUserSafetyRecordInputBillDeliveryType1 | EndUserSafetyRecordInputBillDeliveryType2Type1 |
                EndUserSafetyRecordInputBillDeliveryType3Type1 | None | Unset): How the end user wants their bills. See the
                record's `billDelivery`. `safe_post` needs a `safePostalAddress`.
            bill_delivery_note (None | str | Unset):
            bill_delivery_request (None | str | Unset): Sets `billDeliveryNote`. Deprecated. Send `billDelivery` and
                `billDeliveryNote`. We ignore this field when you send `billDeliveryNote`.
            notes (None | str | Unset):
            concern_first_expressed_on (datetime.date | None | Unset): The day they first expressed a concern about their
                safety, never after today. Today when you leave it out of a new record. For 30 days after it you can't suspend,
                disconnect or archive them unless they ask.
            protected_until (datetime.date | None | Unset): The last day of a longer period agreed with them. It must be
                after the 30 days end. Null clears it.
            last_sought_help_on (datetime.date | None | Unset): The day they last asked for help, never after today. Today
                when you leave it out of a new record. Change it each time they ask.
     """

    identified_reason: EndUserSafetyRecordInputIdentifiedReason | Unset = UNSET
    affected_person_is: EndUserSafetyRecordInputAffectedPersonIsType1 | EndUserSafetyRecordInputAffectedPersonIsType2Type1 | EndUserSafetyRecordInputAffectedPersonIsType3Type1 | None | Unset = UNSET
    affected_login: None | Unset | UUID = UNSET
    agreed_communication_method: EndUserSafetyRecordInputAgreedCommunicationMethodType1 | EndUserSafetyRecordInputAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordInputAgreedCommunicationMethodType3Type1 | None | Unset = UNSET
    agreed_communication_time: None | str | Unset = UNSET
    suppress_contact_disclosure: bool | Unset = True
    safe_contact_number: None | str | Unset = UNSET
    safe_contact_email: None | str | Unset = UNSET
    safe_postal_address: EndUserAddress | None | Unset = UNSET
    bill_delivery: EndUserSafetyRecordInputBillDeliveryType1 | EndUserSafetyRecordInputBillDeliveryType2Type1 | EndUserSafetyRecordInputBillDeliveryType3Type1 | None | Unset = UNSET
    bill_delivery_note: None | str | Unset = UNSET
    bill_delivery_request: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    concern_first_expressed_on: datetime.date | None | Unset = UNSET
    protected_until: datetime.date | None | Unset = UNSET
    last_sought_help_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        identified_reason: str | Unset = UNSET
        if not isinstance(self.identified_reason, Unset):
            identified_reason = self.identified_reason


        affected_person_is: None | str | Unset
        if isinstance(self.affected_person_is, Unset):
            affected_person_is = UNSET
        elif isinstance(self.affected_person_is, str):
            affected_person_is = self.affected_person_is
        elif isinstance(self.affected_person_is, str):
            affected_person_is = self.affected_person_is
        elif isinstance(self.affected_person_is, str):
            affected_person_is = self.affected_person_is
        else:
            affected_person_is = self.affected_person_is

        affected_login: None | str | Unset
        if isinstance(self.affected_login, Unset):
            affected_login = UNSET
        elif isinstance(self.affected_login, UUID):
            affected_login = str(self.affected_login)
        else:
            affected_login = self.affected_login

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

        suppress_contact_disclosure = self.suppress_contact_disclosure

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

        concern_first_expressed_on: None | str | Unset
        if isinstance(self.concern_first_expressed_on, Unset):
            concern_first_expressed_on = UNSET
        elif isinstance(self.concern_first_expressed_on, datetime.date):
            concern_first_expressed_on = self.concern_first_expressed_on.isoformat()
        else:
            concern_first_expressed_on = self.concern_first_expressed_on

        protected_until: None | str | Unset
        if isinstance(self.protected_until, Unset):
            protected_until = UNSET
        elif isinstance(self.protected_until, datetime.date):
            protected_until = self.protected_until.isoformat()
        else:
            protected_until = self.protected_until

        last_sought_help_on: None | str | Unset
        if isinstance(self.last_sought_help_on, Unset):
            last_sought_help_on = UNSET
        elif isinstance(self.last_sought_help_on, datetime.date):
            last_sought_help_on = self.last_sought_help_on.isoformat()
        else:
            last_sought_help_on = self.last_sought_help_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if identified_reason is not UNSET:
            field_dict["identifiedReason"] = identified_reason
        if affected_person_is is not UNSET:
            field_dict["affectedPersonIs"] = affected_person_is
        if affected_login is not UNSET:
            field_dict["affectedLogin"] = affected_login
        if agreed_communication_method is not UNSET:
            field_dict["agreedCommunicationMethod"] = agreed_communication_method
        if agreed_communication_time is not UNSET:
            field_dict["agreedCommunicationTime"] = agreed_communication_time
        if suppress_contact_disclosure is not UNSET:
            field_dict["suppressContactDisclosure"] = suppress_contact_disclosure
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
        if concern_first_expressed_on is not UNSET:
            field_dict["concernFirstExpressedOn"] = concern_first_expressed_on
        if protected_until is not UNSET:
            field_dict["protectedUntil"] = protected_until
        if last_sought_help_on is not UNSET:
            field_dict["lastSoughtHelpOn"] = last_sought_help_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        _identified_reason = d.pop("identifiedReason", UNSET)
        identified_reason: EndUserSafetyRecordInputIdentifiedReason | Unset
        if isinstance(_identified_reason,  Unset):
            identified_reason = UNSET
        else:
            identified_reason = check_end_user_safety_record_input_identified_reason(_identified_reason)




        def _parse_affected_person_is(data: object) -> EndUserSafetyRecordInputAffectedPersonIsType1 | EndUserSafetyRecordInputAffectedPersonIsType2Type1 | EndUserSafetyRecordInputAffectedPersonIsType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                affected_person_is_type_1 = check_end_user_safety_record_input_affected_person_is_type_1(data)



                return affected_person_is_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                affected_person_is_type_2_type_1 = check_end_user_safety_record_input_affected_person_is_type_2_type_1(data)



                return affected_person_is_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                affected_person_is_type_3_type_1 = check_end_user_safety_record_input_affected_person_is_type_3_type_1(data)



                return affected_person_is_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordInputAffectedPersonIsType1 | EndUserSafetyRecordInputAffectedPersonIsType2Type1 | EndUserSafetyRecordInputAffectedPersonIsType3Type1 | None | Unset, data)

        affected_person_is = _parse_affected_person_is(d.pop("affectedPersonIs", UNSET))


        def _parse_affected_login(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                affected_login_type_0 = UUID(data)



                return affected_login_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        affected_login = _parse_affected_login(d.pop("affectedLogin", UNSET))


        def _parse_agreed_communication_method(data: object) -> EndUserSafetyRecordInputAgreedCommunicationMethodType1 | EndUserSafetyRecordInputAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordInputAgreedCommunicationMethodType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_1 = check_end_user_safety_record_input_agreed_communication_method_type_1(data)



                return agreed_communication_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_2_type_1 = check_end_user_safety_record_input_agreed_communication_method_type_2_type_1(data)



                return agreed_communication_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agreed_communication_method_type_3_type_1 = check_end_user_safety_record_input_agreed_communication_method_type_3_type_1(data)



                return agreed_communication_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordInputAgreedCommunicationMethodType1 | EndUserSafetyRecordInputAgreedCommunicationMethodType2Type1 | EndUserSafetyRecordInputAgreedCommunicationMethodType3Type1 | None | Unset, data)

        agreed_communication_method = _parse_agreed_communication_method(d.pop("agreedCommunicationMethod", UNSET))


        def _parse_agreed_communication_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_communication_time = _parse_agreed_communication_time(d.pop("agreedCommunicationTime", UNSET))


        suppress_contact_disclosure = d.pop("suppressContactDisclosure", UNSET)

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


        def _parse_bill_delivery(data: object) -> EndUserSafetyRecordInputBillDeliveryType1 | EndUserSafetyRecordInputBillDeliveryType2Type1 | EndUserSafetyRecordInputBillDeliveryType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_1 = check_end_user_safety_record_input_bill_delivery_type_1(data)



                return bill_delivery_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_2_type_1 = check_end_user_safety_record_input_bill_delivery_type_2_type_1(data)



                return bill_delivery_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_delivery_type_3_type_1 = check_end_user_safety_record_input_bill_delivery_type_3_type_1(data)



                return bill_delivery_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordInputBillDeliveryType1 | EndUserSafetyRecordInputBillDeliveryType2Type1 | EndUserSafetyRecordInputBillDeliveryType3Type1 | None | Unset, data)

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


        def _parse_concern_first_expressed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                concern_first_expressed_on_type_0 = datetime.date.fromisoformat(data)



                return concern_first_expressed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        concern_first_expressed_on = _parse_concern_first_expressed_on(d.pop("concernFirstExpressedOn", UNSET))


        def _parse_protected_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                protected_until_type_0 = datetime.date.fromisoformat(data)



                return protected_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        protected_until = _parse_protected_until(d.pop("protectedUntil", UNSET))


        def _parse_last_sought_help_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sought_help_on_type_0 = datetime.date.fromisoformat(data)



                return last_sought_help_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        last_sought_help_on = _parse_last_sought_help_on(d.pop("lastSoughtHelpOn", UNSET))


        end_user_safety_record_input = cls(
            identified_reason=identified_reason,
            affected_person_is=affected_person_is,
            affected_login=affected_login,
            agreed_communication_method=agreed_communication_method,
            agreed_communication_time=agreed_communication_time,
            suppress_contact_disclosure=suppress_contact_disclosure,
            safe_contact_number=safe_contact_number,
            safe_contact_email=safe_contact_email,
            safe_postal_address=safe_postal_address,
            bill_delivery=bill_delivery,
            bill_delivery_note=bill_delivery_note,
            bill_delivery_request=bill_delivery_request,
            notes=notes,
            concern_first_expressed_on=concern_first_expressed_on,
            protected_until=protected_until,
            last_sought_help_on=last_sought_help_on,
        )


        end_user_safety_record_input.additional_properties = d
        return end_user_safety_record_input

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
