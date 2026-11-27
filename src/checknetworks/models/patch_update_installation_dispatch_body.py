from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PatchUpdateInstallationDispatchBody")



@_attrs_define
class PatchUpdateInstallationDispatchBody:
    """ 
        Attributes:
            order_id (str): The nbn Order ID to update the Dispatch Details for.
                For Example: "ORD000000000000"
            authority_to_leave (bool): Whether nbn has the authority to leave the device.
            delivery_instructions (str | Unset): Instructions for the delivery.
            delivery_contact_type (str | Unset): Delivery Contact, Type of Contact
            delivery_contact_name (str | Unset): Delivery Contact, Name of the Contact Person
            delivery_contact_phone (str | Unset): Delivery Contact, Contact Phone Number
            delivery_contact_email (str | Unset): Delivery Contact, Contact Email Address
            address_line_1 (str | Unset): Delivery To Address, Address Line #1
            address_line_2 (str | Unset): Delivery To Address, Address Line #2
            address_line_3 (str | Unset): Delivery To Address, Address Line #3
            locality_name (str | Unset): Delivery To Address, Name of Locality (Town / Suburb)
            state_territory_code (str | Unset): Delivery To Address, State/Territory
            post_code (str | Unset): Delivery To Address, PostCode
            installation_workforce (str | Unset): Details of the Installation Workforce. e.g., "NBN Co Install End User"
     """

    order_id: str
    authority_to_leave: bool
    delivery_instructions: str | Unset = UNSET
    delivery_contact_type: str | Unset = UNSET
    delivery_contact_name: str | Unset = UNSET
    delivery_contact_phone: str | Unset = UNSET
    delivery_contact_email: str | Unset = UNSET
    address_line_1: str | Unset = UNSET
    address_line_2: str | Unset = UNSET
    address_line_3: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    post_code: str | Unset = UNSET
    installation_workforce: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        authority_to_leave = self.authority_to_leave

        delivery_instructions = self.delivery_instructions

        delivery_contact_type = self.delivery_contact_type

        delivery_contact_name = self.delivery_contact_name

        delivery_contact_phone = self.delivery_contact_phone

        delivery_contact_email = self.delivery_contact_email

        address_line_1 = self.address_line_1

        address_line_2 = self.address_line_2

        address_line_3 = self.address_line_3

        locality_name = self.locality_name

        state_territory_code = self.state_territory_code

        post_code = self.post_code

        installation_workforce = self.installation_workforce


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "authorityToLeave": authority_to_leave,
        })
        if delivery_instructions is not UNSET:
            field_dict["deliveryInstructions"] = delivery_instructions
        if delivery_contact_type is not UNSET:
            field_dict["deliveryContactType"] = delivery_contact_type
        if delivery_contact_name is not UNSET:
            field_dict["deliveryContactName"] = delivery_contact_name
        if delivery_contact_phone is not UNSET:
            field_dict["deliveryContactPhone"] = delivery_contact_phone
        if delivery_contact_email is not UNSET:
            field_dict["deliveryContactEmail"] = delivery_contact_email
        if address_line_1 is not UNSET:
            field_dict["addressLine1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["addressLine2"] = address_line_2
        if address_line_3 is not UNSET:
            field_dict["addressLine3"] = address_line_3
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name
        if state_territory_code is not UNSET:
            field_dict["stateTerritoryCode"] = state_territory_code
        if post_code is not UNSET:
            field_dict["postCode"] = post_code
        if installation_workforce is not UNSET:
            field_dict["installationWorkforce"] = installation_workforce

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("orderId")

        authority_to_leave = d.pop("authorityToLeave")

        delivery_instructions = d.pop("deliveryInstructions", UNSET)

        delivery_contact_type = d.pop("deliveryContactType", UNSET)

        delivery_contact_name = d.pop("deliveryContactName", UNSET)

        delivery_contact_phone = d.pop("deliveryContactPhone", UNSET)

        delivery_contact_email = d.pop("deliveryContactEmail", UNSET)

        address_line_1 = d.pop("addressLine1", UNSET)

        address_line_2 = d.pop("addressLine2", UNSET)

        address_line_3 = d.pop("addressLine3", UNSET)

        locality_name = d.pop("localityName", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        post_code = d.pop("postCode", UNSET)

        installation_workforce = d.pop("installationWorkforce", UNSET)

        patch_update_installation_dispatch_body = cls(
            order_id=order_id,
            authority_to_leave=authority_to_leave,
            delivery_instructions=delivery_instructions,
            delivery_contact_type=delivery_contact_type,
            delivery_contact_name=delivery_contact_name,
            delivery_contact_phone=delivery_contact_phone,
            delivery_contact_email=delivery_contact_email,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            address_line_3=address_line_3,
            locality_name=locality_name,
            state_territory_code=state_territory_code,
            post_code=post_code,
            installation_workforce=installation_workforce,
        )


        patch_update_installation_dispatch_body.additional_properties = d
        return patch_update_installation_dispatch_body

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
