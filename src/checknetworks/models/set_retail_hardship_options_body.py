from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetRetailHardshipOptionsBody")



@_attrs_define
class SetRetailHardshipOptionsBody:
    """ 
        Attributes:
            options (list[str]):
            contact_phone (None | str | Unset): Leave out to keep the one you have. Null clears it.
            contact_email (None | str | Unset): Leave out to keep the one you have. Null clears it.
            policy_url (None | str | Unset): Must start with `https://`. Leave out to keep the one you have. Null clears it.
     """

    options: list[str]
    contact_phone: None | str | Unset = UNSET
    contact_email: None | str | Unset = UNSET
    policy_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        options = self.options



        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        policy_url: None | str | Unset
        if isinstance(self.policy_url, Unset):
            policy_url = UNSET
        else:
            policy_url = self.policy_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "options": options,
        })
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if contact_email is not UNSET:
            field_dict["contactEmail"] = contact_email
        if policy_url is not UNSET:
            field_dict["policyUrl"] = policy_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        options = cast(list[str], d.pop("options"))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contactEmail", UNSET))


        def _parse_policy_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        policy_url = _parse_policy_url(d.pop("policyUrl", UNSET))


        set_retail_hardship_options_body = cls(
            options=options,
            contact_phone=contact_phone,
            contact_email=contact_email,
            policy_url=policy_url,
        )


        set_retail_hardship_options_body.additional_properties = d
        return set_retail_hardship_options_body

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
