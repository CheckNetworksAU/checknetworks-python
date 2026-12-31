from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_payment_method_setup_body_method import check_create_end_user_payment_method_setup_body_method
from ..models.create_end_user_payment_method_setup_body_method import CreateEndUserPaymentMethodSetupBodyMethod
from typing import cast






T = TypeVar("T", bound="CreateEndUserPaymentMethodSetupBody")



@_attrs_define
class CreateEndUserPaymentMethodSetupBody:
    """ 
        Attributes:
            method (CreateEndUserPaymentMethodSetupBodyMethod): What the end user sets up.
            return_url (str): Where to send the end user afterwards. An `https` URL on your own website's host or your end-
                user portal's domain. Example: https://www.example.com.au/account/payment.
     """

    method: CreateEndUserPaymentMethodSetupBodyMethod
    return_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        return_url = self.return_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "returnUrl": return_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = check_create_end_user_payment_method_setup_body_method(d.pop("method"))




        return_url = d.pop("returnUrl")

        create_end_user_payment_method_setup_body = cls(
            method=method,
            return_url=return_url,
        )


        create_end_user_payment_method_setup_body.additional_properties = d
        return create_end_user_payment_method_setup_body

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
