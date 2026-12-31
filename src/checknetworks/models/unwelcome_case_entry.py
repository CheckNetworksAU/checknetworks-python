from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.unwelcome_case_entry_delivery_type_1 import check_unwelcome_case_entry_delivery_type_1
from ..models.unwelcome_case_entry_delivery_type_1 import UnwelcomeCaseEntryDeliveryType1
from ..models.unwelcome_case_entry_delivery_type_2_type_1 import check_unwelcome_case_entry_delivery_type_2_type_1
from ..models.unwelcome_case_entry_delivery_type_2_type_1 import UnwelcomeCaseEntryDeliveryType2Type1
from ..models.unwelcome_case_entry_delivery_type_3_type_1 import check_unwelcome_case_entry_delivery_type_3_type_1
from ..models.unwelcome_case_entry_delivery_type_3_type_1 import UnwelcomeCaseEntryDeliveryType3Type1
from ..models.unwelcome_case_entry_kind import check_unwelcome_case_entry_kind
from ..models.unwelcome_case_entry_kind import UnwelcomeCaseEntryKind
from ..models.unwelcome_case_entry_letter_type_1 import check_unwelcome_case_entry_letter_type_1
from ..models.unwelcome_case_entry_letter_type_1 import UnwelcomeCaseEntryLetterType1
from ..models.unwelcome_case_entry_letter_type_2_type_1 import check_unwelcome_case_entry_letter_type_2_type_1
from ..models.unwelcome_case_entry_letter_type_2_type_1 import UnwelcomeCaseEntryLetterType2Type1
from ..models.unwelcome_case_entry_letter_type_3_type_1 import check_unwelcome_case_entry_letter_type_3_type_1
from ..models.unwelcome_case_entry_letter_type_3_type_1 import UnwelcomeCaseEntryLetterType3Type1
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="UnwelcomeCaseEntry")



@_attrs_define
class UnwelcomeCaseEntry:
    """ One thing that happened on a case.

        Attributes:
            id (UUID):
            kind (UnwelcomeCaseEntryKind):
            occurred_at (datetime.datetime):
            letter (None | UnwelcomeCaseEntryLetterType1 | UnwelcomeCaseEntryLetterType2Type1 |
                UnwelcomeCaseEntryLetterType3Type1): Which letter it is. Null unless `kind` is `letter`.
            delivery (None | UnwelcomeCaseEntryDeliveryType1 | UnwelcomeCaseEntryDeliveryType2Type1 |
                UnwelcomeCaseEntryDeliveryType3Type1): `email` when we emailed it, `own` when you send it yourself.
            sent_at (datetime.datetime | None): When a letter went. Null on one you have prepared and not marked sent.
            subject (None | str): A letter's subject, or the dates and times a complaint gave.
            body (str): What was recorded, or the letter's words as they went.
     """

    id: UUID
    kind: UnwelcomeCaseEntryKind
    occurred_at: datetime.datetime
    letter: None | UnwelcomeCaseEntryLetterType1 | UnwelcomeCaseEntryLetterType2Type1 | UnwelcomeCaseEntryLetterType3Type1
    delivery: None | UnwelcomeCaseEntryDeliveryType1 | UnwelcomeCaseEntryDeliveryType2Type1 | UnwelcomeCaseEntryDeliveryType3Type1
    sent_at: datetime.datetime | None
    subject: None | str
    body: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        occurred_at = self.occurred_at.isoformat()

        letter: None | str
        if isinstance(self.letter, str):
            letter = self.letter
        elif isinstance(self.letter, str):
            letter = self.letter
        elif isinstance(self.letter, str):
            letter = self.letter
        else:
            letter = self.letter

        delivery: None | str
        if isinstance(self.delivery, str):
            delivery = self.delivery
        elif isinstance(self.delivery, str):
            delivery = self.delivery
        elif isinstance(self.delivery, str):
            delivery = self.delivery
        else:
            delivery = self.delivery

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        subject: None | str
        subject = self.subject

        body = self.body


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "occurredAt": occurred_at,
            "letter": letter,
            "delivery": delivery,
            "sentAt": sent_at,
            "subject": subject,
            "body": body,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_unwelcome_case_entry_kind(d.pop("kind"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        def _parse_letter(data: object) -> None | UnwelcomeCaseEntryLetterType1 | UnwelcomeCaseEntryLetterType2Type1 | UnwelcomeCaseEntryLetterType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                letter_type_1 = check_unwelcome_case_entry_letter_type_1(data)



                return letter_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                letter_type_2_type_1 = check_unwelcome_case_entry_letter_type_2_type_1(data)



                return letter_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                letter_type_3_type_1 = check_unwelcome_case_entry_letter_type_3_type_1(data)



                return letter_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UnwelcomeCaseEntryLetterType1 | UnwelcomeCaseEntryLetterType2Type1 | UnwelcomeCaseEntryLetterType3Type1, data)

        letter = _parse_letter(d.pop("letter"))


        def _parse_delivery(data: object) -> None | UnwelcomeCaseEntryDeliveryType1 | UnwelcomeCaseEntryDeliveryType2Type1 | UnwelcomeCaseEntryDeliveryType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_1 = check_unwelcome_case_entry_delivery_type_1(data)



                return delivery_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_2_type_1 = check_unwelcome_case_entry_delivery_type_2_type_1(data)



                return delivery_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_type_3_type_1 = check_unwelcome_case_entry_delivery_type_3_type_1(data)



                return delivery_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UnwelcomeCaseEntryDeliveryType1 | UnwelcomeCaseEntryDeliveryType2Type1 | UnwelcomeCaseEntryDeliveryType3Type1, data)

        delivery = _parse_delivery(d.pop("delivery"))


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


        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))


        body = d.pop("body")

        unwelcome_case_entry = cls(
            id=id,
            kind=kind,
            occurred_at=occurred_at,
            letter=letter,
            delivery=delivery,
            sent_at=sent_at,
            subject=subject,
            body=body,
        )


        unwelcome_case_entry.additional_properties = d
        return unwelcome_case_entry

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
