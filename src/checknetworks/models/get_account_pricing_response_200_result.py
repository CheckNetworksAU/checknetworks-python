from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_account_pricing_response_200_result_products import GetAccountPricingResponse200ResultProducts





T = TypeVar("T", bound="GetAccountPricingResponse200Result")



@_attrs_define
class GetAccountPricingResponse200Result:
    """ 
        Attributes:
            products (GetAccountPricingResponse200ResultProducts | Unset): One array for each product range your account has
                access to, by the range's name. To group by what a product is, use each row's `family`.
     """

    products: GetAccountPricingResponse200ResultProducts | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_pricing_response_200_result_products import GetAccountPricingResponse200ResultProducts # noqa: PLC0415
        products: dict[str, Any] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = self.products.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if products is not UNSET:
            field_dict["products"] = products

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_pricing_response_200_result_products import GetAccountPricingResponse200ResultProducts # noqa: PLC0415
        d = dict(src_dict)
        _products = d.pop("products", UNSET)
        products: GetAccountPricingResponse200ResultProducts | Unset
        if isinstance(_products,  Unset):
            products = UNSET
        else:
            products = GetAccountPricingResponse200ResultProducts.from_dict(_products)




        get_account_pricing_response_200_result = cls(
            products=products,
        )


        get_account_pricing_response_200_result.additional_properties = d
        return get_account_pricing_response_200_result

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
