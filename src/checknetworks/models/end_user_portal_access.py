from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_portal_access_missing_contacts_item import check_end_user_portal_access_missing_contacts_item
from ..models.end_user_portal_access_missing_contacts_item import EndUserPortalAccessMissingContactsItem
from ..models.end_user_portal_access_waiting_on_item import check_end_user_portal_access_waiting_on_item
from ..models.end_user_portal_access_waiting_on_item import EndUserPortalAccessWaitingOnItem
from typing import cast






T = TypeVar("T", bound="EndUserPortalAccess")



@_attrs_define
class EndUserPortalAccess:
    """ Whether your end-user portal is open to your end users. It opens once you
    have published both your complaints process and your DFV statement, and
    filled in your support phone and hours in Portal Branding. Until then your
    end users cannot sign in, and every page of the portal shows that it is not
    available yet, with your name and support details. A portal that has opened
    once stays open without a support phone or hours. `missingContacts` says
    which to fill in.

        Attributes:
            open_ (bool): Your end users can sign in and read your published texts.
            waiting_on (list[EndUserPortalAccessWaitingOnItem]): What the portal still waits on, in this order. You publish
                the first two
                in Retail Settings. Set the others with `PATCH /end-user-portal/branding`.
                Empty when `open` is true.
            missing_contacts (list[EndUserPortalAccessMissingContactsItem]): The support details you have not filled in,
                whether or not the portal is
                open. Your end users must be told how to reach you and when.
     """

    open_: bool
    waiting_on: list[EndUserPortalAccessWaitingOnItem]
    missing_contacts: list[EndUserPortalAccessMissingContactsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        open_ = self.open_

        waiting_on = []
        for waiting_on_item_data in self.waiting_on:
            waiting_on_item: str = waiting_on_item_data
            waiting_on.append(waiting_on_item)



        missing_contacts = []
        for missing_contacts_item_data in self.missing_contacts:
            missing_contacts_item: str = missing_contacts_item_data
            missing_contacts.append(missing_contacts_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "open": open_,
            "waitingOn": waiting_on,
            "missingContacts": missing_contacts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        open_ = d.pop("open")

        waiting_on = []
        _waiting_on = d.pop("waitingOn")
        for waiting_on_item_data in (_waiting_on):
            waiting_on_item = check_end_user_portal_access_waiting_on_item(waiting_on_item_data)



            waiting_on.append(waiting_on_item)


        missing_contacts = []
        _missing_contacts = d.pop("missingContacts")
        for missing_contacts_item_data in (_missing_contacts):
            missing_contacts_item = check_end_user_portal_access_missing_contacts_item(missing_contacts_item_data)



            missing_contacts.append(missing_contacts_item)


        end_user_portal_access = cls(
            open_=open_,
            waiting_on=waiting_on,
            missing_contacts=missing_contacts,
        )


        end_user_portal_access.additional_properties = d
        return end_user_portal_access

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
