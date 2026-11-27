from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.patch_account_billing_details_body_billing_address import PatchAccountBillingDetailsBodyBillingAddress
  from ..models.patch_account_billing_details_body_billing_contact import PatchAccountBillingDetailsBodyBillingContact





T = TypeVar("T", bound="PatchAccountBillingDetailsBody")



@_attrs_define
class PatchAccountBillingDetailsBody:
    """ 
        Attributes:
            billing_address (PatchAccountBillingDetailsBodyBillingAddress | Unset):
            billing_contact (PatchAccountBillingDetailsBodyBillingContact | Unset):
     """

    billing_address: PatchAccountBillingDetailsBodyBillingAddress | Unset = UNSET
    billing_contact: PatchAccountBillingDetailsBodyBillingContact | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_account_billing_details_body_billing_address import PatchAccountBillingDetailsBodyBillingAddress # noqa: PLC0415
        from ..models.patch_account_billing_details_body_billing_contact import PatchAccountBillingDetailsBodyBillingContact # noqa: PLC0415
        billing_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address, Unset):
            billing_address = self.billing_address.to_dict()

        billing_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_contact, Unset):
            billing_contact = self.billing_contact.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if billing_contact is not UNSET:
            field_dict["billingContact"] = billing_contact

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_account_billing_details_body_billing_address import PatchAccountBillingDetailsBodyBillingAddress # noqa: PLC0415
        from ..models.patch_account_billing_details_body_billing_contact import PatchAccountBillingDetailsBodyBillingContact # noqa: PLC0415
        d = dict(src_dict)
        _billing_address = d.pop("billingAddress", UNSET)
        billing_address: PatchAccountBillingDetailsBodyBillingAddress | Unset
        if isinstance(_billing_address,  Unset):
            billing_address = UNSET
        else:
            billing_address = PatchAccountBillingDetailsBodyBillingAddress.from_dict(_billing_address)




        _billing_contact = d.pop("billingContact", UNSET)
        billing_contact: PatchAccountBillingDetailsBodyBillingContact | Unset
        if isinstance(_billing_contact,  Unset):
            billing_contact = UNSET
        else:
            billing_contact = PatchAccountBillingDetailsBodyBillingContact.from_dict(_billing_contact)




        patch_account_billing_details_body = cls(
            billing_address=billing_address,
            billing_contact=billing_contact,
        )


        patch_account_billing_details_body.additional_properties = d
        return patch_account_billing_details_body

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
