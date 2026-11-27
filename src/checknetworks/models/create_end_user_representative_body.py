from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_representative_body_authorities_item import check_create_end_user_representative_body_authorities_item
from ..models.create_end_user_representative_body_authorities_item import CreateEndUserRepresentativeBodyAuthoritiesItem
from ..models.create_end_user_representative_body_kind import check_create_end_user_representative_body_kind
from ..models.create_end_user_representative_body_kind import CreateEndUserRepresentativeBodyKind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateEndUserRepresentativeBody")



@_attrs_define
class CreateEndUserRepresentativeBody:
    """ 
        Attributes:
            name (str):
            kind (CreateEndUserRepresentativeBodyKind):
            authorities (list[CreateEndUserRepresentativeBodyAuthoritiesItem]):
            email (None | str | Unset):
            phone (None | str | Unset):
            notes (None | str | Unset):
     """

    name: str
    kind: CreateEndUserRepresentativeBodyKind
    authorities: list[CreateEndUserRepresentativeBodyAuthoritiesItem]
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        kind: str = self.kind

        authorities = []
        for authorities_item_data in self.authorities:
            authorities_item: str = authorities_item_data
            authorities.append(authorities_item)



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

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "kind": kind,
            "authorities": authorities,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        kind = check_create_end_user_representative_body_kind(d.pop("kind"))




        authorities = []
        _authorities = d.pop("authorities")
        for authorities_item_data in (_authorities):
            authorities_item = check_create_end_user_representative_body_authorities_item(authorities_item_data)



            authorities.append(authorities_item)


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


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_end_user_representative_body = cls(
            name=name,
            kind=kind,
            authorities=authorities,
            email=email,
            phone=phone,
            notes=notes,
        )


        create_end_user_representative_body.additional_properties = d
        return create_end_user_representative_body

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
