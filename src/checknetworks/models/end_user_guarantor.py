from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_record_file import EndUserRecordFile





T = TypeVar("T", bound="EndUserGuarantor")



@_attrs_define
class EndUserGuarantor:
    """ Someone who guarantees what an end user owes you.

        Attributes:
            id (UUID):  Example: 5e2b8c47-1d90-4a36-9f7c-8b3e6a0d2f14.
            name (None | str):
            email (None | str):
            phone (None | str):
            address (None | str):
            guarantees (str): What they guarantee.
            advice_text (str): What you told them about the guarantee and its effect.
            advice_given_on (datetime.date):  Example: 2026-08-31.
            guaranteed_on (datetime.date):  Example: 2026-08-31.
            cooling_off_ends_on (datetime.date): The last day they can cancel, 10 working days after the guarantee. Example:
                2026-09-14.
            cancelled_on (datetime.date | None):
            files (list[EndUserRecordFile]):
            created_at (datetime.datetime | None):
     """

    id: UUID
    name: None | str
    email: None | str
    phone: None | str
    address: None | str
    guarantees: str
    advice_text: str
    advice_given_on: datetime.date
    guaranteed_on: datetime.date
    cooling_off_ends_on: datetime.date
    cancelled_on: datetime.date | None
    files: list[EndUserRecordFile]
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        id = str(self.id)

        name: None | str
        name = self.name

        email: None | str
        email = self.email

        phone: None | str
        phone = self.phone

        address: None | str
        address = self.address

        guarantees = self.guarantees

        advice_text = self.advice_text

        advice_given_on = self.advice_given_on.isoformat()

        guaranteed_on = self.guaranteed_on.isoformat()

        cooling_off_ends_on = self.cooling_off_ends_on.isoformat()

        cancelled_on: None | str
        if isinstance(self.cancelled_on, datetime.date):
            cancelled_on = self.cancelled_on.isoformat()
        else:
            cancelled_on = self.cancelled_on

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)



        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "guarantees": guarantees,
            "adviceText": advice_text,
            "adviceGivenOn": advice_given_on,
            "guaranteedOn": guaranteed_on,
            "coolingOffEndsOn": cooling_off_ends_on,
            "cancelledOn": cancelled_on,
            "files": files,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phone = _parse_phone(d.pop("phone"))


        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        guarantees = d.pop("guarantees")

        advice_text = d.pop("adviceText")

        advice_given_on = datetime.date.fromisoformat(d.pop("adviceGivenOn"))




        guaranteed_on = datetime.date.fromisoformat(d.pop("guaranteedOn"))




        cooling_off_ends_on = datetime.date.fromisoformat(d.pop("coolingOffEndsOn"))




        def _parse_cancelled_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_on_type_0 = datetime.date.fromisoformat(data)



                return cancelled_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        cancelled_on = _parse_cancelled_on(d.pop("cancelledOn"))


        files = []
        _files = d.pop("files")
        for files_item_data in (_files):
            files_item = EndUserRecordFile.from_dict(files_item_data)



            files.append(files_item)


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        end_user_guarantor = cls(
            id=id,
            name=name,
            email=email,
            phone=phone,
            address=address,
            guarantees=guarantees,
            advice_text=advice_text,
            advice_given_on=advice_given_on,
            guaranteed_on=guaranteed_on,
            cooling_off_ends_on=cooling_off_ends_on,
            cancelled_on=cancelled_on,
            files=files,
            created_at=created_at,
        )


        end_user_guarantor.additional_properties = d
        return end_user_guarantor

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
