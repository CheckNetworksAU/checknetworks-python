from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_order_numbers_item_route_type_type_1 import check_number_order_numbers_item_route_type_type_1
from ..models.number_order_numbers_item_route_type_type_1 import NumberOrderNumbersItemRouteTypeType1
from ..models.number_order_numbers_item_route_type_type_2_type_1 import check_number_order_numbers_item_route_type_type_2_type_1
from ..models.number_order_numbers_item_route_type_type_2_type_1 import NumberOrderNumbersItemRouteTypeType2Type1
from ..models.number_order_numbers_item_route_type_type_3_type_1 import check_number_order_numbers_item_route_type_type_3_type_1
from ..models.number_order_numbers_item_route_type_type_3_type_1 import NumberOrderNumbersItemRouteTypeType3Type1
from typing import cast






T = TypeVar("T", bound="NumberOrderNumbersItem")



@_attrs_define
class NumberOrderNumbersItem:
    """ 
        Attributes:
            number (str): E.164 digits, with no leading `+`. Example: 61755512340.
            route_type (None | NumberOrderNumbersItemRouteTypeType1 | NumberOrderNumbersItemRouteTypeType2Type1 |
                NumberOrderNumbersItemRouteTypeType3Type1): How the number's calls are routed, as `GET /numbers/{number}` shows
                it.
            route_target (None | str): The route's destination, as `GET /numbers/{number}` shows it.
     """

    number: str
    route_type: None | NumberOrderNumbersItemRouteTypeType1 | NumberOrderNumbersItemRouteTypeType2Type1 | NumberOrderNumbersItemRouteTypeType3Type1
    route_target: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        route_type: None | str
        if isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        else:
            route_type = self.route_type

        route_target: None | str
        route_target = self.route_target


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "routeType": route_type,
            "routeTarget": route_target,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        def _parse_route_type(data: object) -> None | NumberOrderNumbersItemRouteTypeType1 | NumberOrderNumbersItemRouteTypeType2Type1 | NumberOrderNumbersItemRouteTypeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_1 = check_number_order_numbers_item_route_type_type_1(data)



                return route_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_2_type_1 = check_number_order_numbers_item_route_type_type_2_type_1(data)



                return route_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_3_type_1 = check_number_order_numbers_item_route_type_type_3_type_1(data)



                return route_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberOrderNumbersItemRouteTypeType1 | NumberOrderNumbersItemRouteTypeType2Type1 | NumberOrderNumbersItemRouteTypeType3Type1, data)

        route_type = _parse_route_type(d.pop("routeType"))


        def _parse_route_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        route_target = _parse_route_target(d.pop("routeTarget"))


        number_order_numbers_item = cls(
            number=number,
            route_type=route_type,
            route_target=route_target,
        )


        number_order_numbers_item.additional_properties = d
        return number_order_numbers_item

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
