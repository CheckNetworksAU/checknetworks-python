from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="CreateEndUsersFromXeroContactsResponse201ResultCreatedItem")



@_attrs_define
class CreateEndUsersFromXeroContactsResponse201ResultCreatedItem:
    """ 
        Attributes:
            contact_id (str): The Xero contact it was made from, and is linked to.
            end_user (str): The new end user's number.
            name (str):
     """

    contact_id: str
    end_user: str
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_id = self.contact_id

        end_user = self.end_user

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "contactId": contact_id,
            "endUser": end_user,
            "name": name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contact_id = d.pop("contactId")

        end_user = d.pop("endUser")

        name = d.pop("name")

        create_end_users_from_xero_contacts_response_201_result_created_item = cls(
            contact_id=contact_id,
            end_user=end_user,
            name=name,
        )


        create_end_users_from_xero_contacts_response_201_result_created_item.additional_properties = d
        return create_end_users_from_xero_contacts_response_201_result_created_item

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
