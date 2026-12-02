from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pricing_item_order_type_0_method import check_pricing_item_order_type_0_method
from ..models.pricing_item_order_type_0_method import PricingItemOrderType0Method
from ..models.pricing_item_order_type_0_select_by_type_1 import check_pricing_item_order_type_0_select_by_type_1
from ..models.pricing_item_order_type_0_select_by_type_1 import PricingItemOrderType0SelectByType1
from ..models.pricing_item_order_type_0_select_by_type_2_type_1 import check_pricing_item_order_type_0_select_by_type_2_type_1
from ..models.pricing_item_order_type_0_select_by_type_2_type_1 import PricingItemOrderType0SelectByType2Type1
from ..models.pricing_item_order_type_0_select_by_type_3_type_1 import check_pricing_item_order_type_0_select_by_type_3_type_1
from ..models.pricing_item_order_type_0_select_by_type_3_type_1 import PricingItemOrderType0SelectByType3Type1
from typing import cast

if TYPE_CHECKING:
  from ..models.pricing_item_order_type_0_body import PricingItemOrderType0Body





T = TypeVar("T", bound="PricingItemOrderType0")



@_attrs_define
class PricingItemOrderType0:
    """ How to order the product by API, or null when it cannot be: Enterprise Ethernet, Ethernet Access, licences, add-ons
    and fees are ordered through us, and some number types are ordered through your account manager. Send `method` to
    `path` with every field of `body` as it is, plus the call's own fields, which its reference lists. The call may
    still refuse the order, as it would any other.

        Attributes:
            method (PricingItemOrderType0Method):
            path (str): The call, as the reference names it. A `{id}` in it is the object the order is for, such as the VPN
                group a dedicated IP is added to. Example: /trunks.
            body (PricingItemOrderType0Body): The request fields that choose this product on the call, with their values.
                Empty when the call orders one product only, or when `selectBy` says how to choose it. Example: {'type':
                'ultimate'}.
            quantity_field (None | str): The request field that says how many to order, or null when one call orders one:
                `channels` on an Ultimate trunk, `names` (one VPN user for each name) and `blockSize` for geographic numbers,
                which takes 1, 10 or 100. Example: channels.
            select_by (None | PricingItemOrderType0SelectByType1 | PricingItemOrderType0SelectByType2Type1 |
                PricingItemOrderType0SelectByType3Type1): `qualification` on an NBN or Opticomm plan, which you choose for each
                address: qualify it with `GET /data/sq/{locId}`, take the `availablePlans` entry whose `productSku` is this
                row's, and send that entry's `sku` as `bandwidthProductSku` to `POST /data/orders` with the `locId`. A plan the
                address does not list cannot be ordered there. Null on every other row.
     """

    method: PricingItemOrderType0Method
    path: str
    body: PricingItemOrderType0Body
    quantity_field: None | str
    select_by: None | PricingItemOrderType0SelectByType1 | PricingItemOrderType0SelectByType2Type1 | PricingItemOrderType0SelectByType3Type1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pricing_item_order_type_0_body import PricingItemOrderType0Body # noqa: PLC0415
        method: str = self.method

        path = self.path

        body = self.body.to_dict()

        quantity_field: None | str
        quantity_field = self.quantity_field

        select_by: None | str
        if isinstance(self.select_by, str):
            select_by = self.select_by
        elif isinstance(self.select_by, str):
            select_by = self.select_by
        elif isinstance(self.select_by, str):
            select_by = self.select_by
        else:
            select_by = self.select_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "path": path,
            "body": body,
            "quantityField": quantity_field,
            "selectBy": select_by,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_item_order_type_0_body import PricingItemOrderType0Body # noqa: PLC0415
        d = dict(src_dict)
        method = check_pricing_item_order_type_0_method(d.pop("method"))




        path = d.pop("path")

        body = PricingItemOrderType0Body.from_dict(d.pop("body"))




        def _parse_quantity_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        quantity_field = _parse_quantity_field(d.pop("quantityField"))


        def _parse_select_by(data: object) -> None | PricingItemOrderType0SelectByType1 | PricingItemOrderType0SelectByType2Type1 | PricingItemOrderType0SelectByType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                select_by_type_1 = check_pricing_item_order_type_0_select_by_type_1(data)



                return select_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                select_by_type_2_type_1 = check_pricing_item_order_type_0_select_by_type_2_type_1(data)



                return select_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                select_by_type_3_type_1 = check_pricing_item_order_type_0_select_by_type_3_type_1(data)



                return select_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PricingItemOrderType0SelectByType1 | PricingItemOrderType0SelectByType2Type1 | PricingItemOrderType0SelectByType3Type1, data)

        select_by = _parse_select_by(d.pop("selectBy"))


        pricing_item_order_type_0 = cls(
            method=method,
            path=path,
            body=body,
            quantity_field=quantity_field,
            select_by=select_by,
        )


        pricing_item_order_type_0.additional_properties = d
        return pricing_item_order_type_0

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
