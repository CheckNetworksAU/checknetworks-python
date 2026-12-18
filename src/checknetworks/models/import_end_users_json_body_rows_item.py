from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_end_users_json_body_rows_item_type import check_import_end_users_json_body_rows_item_type
from ..models.import_end_users_json_body_rows_item_type import ImportEndUsersJsonBodyRowsItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ImportEndUsersJsonBodyRowsItem")



@_attrs_define
class ImportEndUsersJsonBodyRowsItem:
    """ 
        Attributes:
            name (str):
            type_ (ImportEndUsersJsonBodyRowsItemType | Unset):  Default: 'residential'.
            business_name (str | Unset): The same as `business_name`, in the API's own case.
            email (str | Unset):
            phone (str | Unset):
            external_ref (str | Unset): The same as `external_ref`, in the API's own case.
            invite (bool | Unset): Send a login invite to `email`, which is then required.
     """

    name: str
    type_: ImportEndUsersJsonBodyRowsItemType | Unset = 'residential'
    business_name: str | Unset = UNSET
    email: str | Unset = UNSET
    phone: str | Unset = UNSET
    external_ref: str | Unset = UNSET
    invite: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        business_name = self.business_name

        email = self.email

        phone = self.phone

        external_ref = self.external_ref

        invite = self.invite


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if business_name is not UNSET:
            field_dict["businessName"] = business_name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if invite is not UNSET:
            field_dict["invite"] = invite

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        _type_ = d.pop("type", UNSET)
        type_: ImportEndUsersJsonBodyRowsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_import_end_users_json_body_rows_item_type(_type_)




        business_name = d.pop("businessName", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        external_ref = d.pop("externalRef", UNSET)

        invite = d.pop("invite", UNSET)

        import_end_users_json_body_rows_item = cls(
            name=name,
            type_=type_,
            business_name=business_name,
            email=email,
            phone=phone,
            external_ref=external_ref,
            invite=invite,
        )


        import_end_users_json_body_rows_item.additional_properties = d
        return import_end_users_json_body_rows_item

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
