from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_payment_method_setup_response_201_result_method import check_create_end_user_payment_method_setup_response_201_result_method
from ..models.create_end_user_payment_method_setup_response_201_result_method import CreateEndUserPaymentMethodSetupResponse201ResultMethod
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserPaymentMethodSetupResponse201Result")



@_attrs_define
class CreateEndUserPaymentMethodSetupResponse201Result:
    """ 
        Attributes:
            url (str): Your gateway's page. Send the end user here.
            expires_at (datetime.datetime): When the page closes. That is 24 hours for a card and 30 minutes for direct
                debit.
            method (CreateEndUserPaymentMethodSetupResponse201ResultMethod):
     """

    url: str
    expires_at: datetime.datetime
    method: CreateEndUserPaymentMethodSetupResponse201ResultMethod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_at = self.expires_at.isoformat()

        method: str = self.method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "expiresAt": expires_at,
            "method": method,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        method = check_create_end_user_payment_method_setup_response_201_result_method(d.pop("method"))




        create_end_user_payment_method_setup_response_201_result = cls(
            url=url,
            expires_at=expires_at,
            method=method,
        )


        create_end_user_payment_method_setup_response_201_result.additional_properties = d
        return create_end_user_payment_method_setup_response_201_result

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
