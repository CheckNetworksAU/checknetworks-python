from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookPaymentMethodEventData")



@_attrs_define
class WebhookPaymentMethodEventData:
    """ 
        Attributes:
            payment_method_id (UUID): The card's public id, as `GET /account/payment-methods` returns it.
            label (None | str): The card as the portal shows it. Example: Visa ···4242.
            brand (None | str):  Example: Visa.
            last_four (None | str):  Example: 4242.
            expiry_month (None | str): The last month the card can be charged, as `YYYY-MM`. Example: 2026-12.
            is_default (bool): Whether it is the card we charge by default.
     """

    payment_method_id: UUID
    label: None | str
    brand: None | str
    last_four: None | str
    expiry_month: None | str
    is_default: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        payment_method_id = str(self.payment_method_id)

        label: None | str
        label = self.label

        brand: None | str
        brand = self.brand

        last_four: None | str
        last_four = self.last_four

        expiry_month: None | str
        expiry_month = self.expiry_month

        is_default = self.is_default


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "paymentMethodId": payment_method_id,
            "label": label,
            "brand": brand,
            "lastFour": last_four,
            "expiryMonth": expiry_month,
            "isDefault": is_default,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        payment_method_id = UUID(d.pop("paymentMethodId"))




        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        def _parse_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand = _parse_brand(d.pop("brand"))


        def _parse_last_four(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_four = _parse_last_four(d.pop("lastFour"))


        def _parse_expiry_month(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expiry_month = _parse_expiry_month(d.pop("expiryMonth"))


        is_default = d.pop("isDefault")

        webhook_payment_method_event_data = cls(
            payment_method_id=payment_method_id,
            label=label,
            brand=brand,
            last_four=last_four,
            expiry_month=expiry_month,
            is_default=is_default,
        )


        webhook_payment_method_event_data.additional_properties = d
        return webhook_payment_method_event_data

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
