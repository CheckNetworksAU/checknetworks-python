from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserGuarantorBody")



@_attrs_define
class CreateEndUserGuarantorBody:
    """ 
        Attributes:
            name (str):
            guarantees (str): What they guarantee.
            advice_text (str): What you told them about the guarantee and its effect.
            advice_given_on (datetime.date):  Example: 2026-08-31.
            guaranteed_on (datetime.date): The day they gave the guarantee, on or after the advice, and today or earlier.
                Example: 2026-08-31.
            email (None | str | Unset):
            phone (None | str | Unset):
            address (None | str | Unset):
     """

    name: str
    guarantees: str
    advice_text: str
    advice_given_on: datetime.date
    guaranteed_on: datetime.date
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        guarantees = self.guarantees

        advice_text = self.advice_text

        advice_given_on = self.advice_given_on.isoformat()

        guaranteed_on = self.guaranteed_on.isoformat()

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "guarantees": guarantees,
            "adviceText": advice_text,
            "adviceGivenOn": advice_given_on,
            "guaranteedOn": guaranteed_on,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if address is not UNSET:
            field_dict["address"] = address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        guarantees = d.pop("guarantees")

        advice_text = d.pop("adviceText")

        advice_given_on = datetime.date.fromisoformat(d.pop("adviceGivenOn"))




        guaranteed_on = datetime.date.fromisoformat(d.pop("guaranteedOn"))




        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        create_end_user_guarantor_body = cls(
            name=name,
            guarantees=guarantees,
            advice_text=advice_text,
            advice_given_on=advice_given_on,
            guaranteed_on=guaranteed_on,
            email=email,
            phone=phone,
            address=address,
        )


        create_end_user_guarantor_body.additional_properties = d
        return create_end_user_guarantor_body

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
