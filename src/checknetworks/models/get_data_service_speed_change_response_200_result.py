from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_data_service_speed_change_response_200_result_options_item import GetDataServiceSpeedChangeResponse200ResultOptionsItem





T = TypeVar("T", bound="GetDataServiceSpeedChangeResponse200Result")



@_attrs_define
class GetDataServiceSpeedChangeResponse200Result:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            current_bandwidth_product_sku (None | str): The bandwidth product the service is on now.
            offered (bool): Whether any speed change is offered.
            not_offered_reason (None | str): Why no speed change is offered. Null when one is.
            currency (str):  Example: AUD.
            options (list[GetDataServiceSpeedChangeResponse200ResultOptionsItem]):
     """

    id: str
    current_bandwidth_product_sku: None | str
    offered: bool
    not_offered_reason: None | str
    currency: str
    options: list[GetDataServiceSpeedChangeResponse200ResultOptionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_speed_change_response_200_result_options_item import GetDataServiceSpeedChangeResponse200ResultOptionsItem # noqa: PLC0415
        id = self.id

        current_bandwidth_product_sku: None | str
        current_bandwidth_product_sku = self.current_bandwidth_product_sku

        offered = self.offered

        not_offered_reason: None | str
        not_offered_reason = self.not_offered_reason

        currency = self.currency

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "currentBandwidthProductSku": current_bandwidth_product_sku,
            "offered": offered,
            "notOfferedReason": not_offered_reason,
            "currency": currency,
            "options": options,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_service_speed_change_response_200_result_options_item import GetDataServiceSpeedChangeResponse200ResultOptionsItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_current_bandwidth_product_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_bandwidth_product_sku = _parse_current_bandwidth_product_sku(d.pop("currentBandwidthProductSku"))


        offered = d.pop("offered")

        def _parse_not_offered_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        not_offered_reason = _parse_not_offered_reason(d.pop("notOfferedReason"))


        currency = d.pop("currency")

        options = []
        _options = d.pop("options")
        for options_item_data in (_options):
            options_item = GetDataServiceSpeedChangeResponse200ResultOptionsItem.from_dict(options_item_data)



            options.append(options_item)


        get_data_service_speed_change_response_200_result = cls(
            id=id,
            current_bandwidth_product_sku=current_bandwidth_product_sku,
            offered=offered,
            not_offered_reason=not_offered_reason,
            currency=currency,
            options=options,
        )


        get_data_service_speed_change_response_200_result.additional_properties = d
        return get_data_service_speed_change_response_200_result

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
