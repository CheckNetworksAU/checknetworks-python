from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SetEndUserServiceBillingBody")



@_attrs_define
class SetEndUserServiceBillingBody:
    """ 
        Attributes:
            plan_id (None | UUID): The plan's `id` (a uuid) from List Retail Plans. Example:
                1d6f3b84-7e2a-4c91-a5d0-6b9e2f4c8a17.
            price (float | None | str):  Example: 45.00.
            setup_fee (float | None | str):
            not_billed (bool):  Example: False.
     """

    plan_id: None | UUID
    price: float | None | str
    setup_fee: float | None | str
    not_billed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        plan_id: None | str
        if isinstance(self.plan_id, UUID):
            plan_id = str(self.plan_id)
        else:
            plan_id = self.plan_id

        price: float | None | str
        price = self.price

        setup_fee: float | None | str
        setup_fee = self.setup_fee

        not_billed = self.not_billed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "planId": plan_id,
            "price": price,
            "setupFee": setup_fee,
            "notBilled": not_billed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_plan_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_id_type_0 = UUID(data)



                return plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        plan_id = _parse_plan_id(d.pop("planId"))


        def _parse_price(data: object) -> float | None | str:
            if data is None:
                return data
            return cast(float | None | str, data)

        price = _parse_price(d.pop("price"))


        def _parse_setup_fee(data: object) -> float | None | str:
            if data is None:
                return data
            return cast(float | None | str, data)

        setup_fee = _parse_setup_fee(d.pop("setupFee"))


        not_billed = d.pop("notBilled")

        set_end_user_service_billing_body = cls(
            plan_id=plan_id,
            price=price,
            setup_fee=setup_fee,
            not_billed=not_billed,
        )


        set_end_user_service_billing_body.additional_properties = d
        return set_end_user_service_billing_body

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
