from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_order_feasibility_response_200_result_reason_code_item import GetOrderFeasibilityResponse200ResultReasonCodeItem
  from ..models.get_order_feasibility_response_200_result_shortfall_item import GetOrderFeasibilityResponse200ResultShortfallItem





T = TypeVar("T", bound="GetOrderFeasibilityResponse200Result")



@_attrs_define
class GetOrderFeasibilityResponse200Result:
    """ 
        Attributes:
            status (str): NBN's verdict on the proposed Connect order. Example: Feasible.
            shortfall (list[GetOrderFeasibilityResponse200ResultShortfallItem] | Unset): The infrastructure nbn would need
                to provide. A "true" value marks work that may bring a New Development Charge.
            reason_code (list[GetOrderFeasibilityResponse200ResultReasonCodeItem] | Unset): Why NBN would reject the order
                as specified.
            service_qualification_type (str | Unset):  Example: ProductOrder.
     """

    status: str
    shortfall: list[GetOrderFeasibilityResponse200ResultShortfallItem] | Unset = UNSET
    reason_code: list[GetOrderFeasibilityResponse200ResultReasonCodeItem] | Unset = UNSET
    service_qualification_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_order_feasibility_response_200_result_reason_code_item import GetOrderFeasibilityResponse200ResultReasonCodeItem # noqa: PLC0415
        from ..models.get_order_feasibility_response_200_result_shortfall_item import GetOrderFeasibilityResponse200ResultShortfallItem # noqa: PLC0415
        status = self.status

        shortfall: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shortfall, Unset):
            shortfall = []
            for shortfall_item_data in self.shortfall:
                shortfall_item = shortfall_item_data.to_dict()
                shortfall.append(shortfall_item)



        reason_code: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = []
            for reason_code_item_data in self.reason_code:
                reason_code_item = reason_code_item_data.to_dict()
                reason_code.append(reason_code_item)



        service_qualification_type = self.service_qualification_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })
        if shortfall is not UNSET:
            field_dict["shortfall"] = shortfall
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if service_qualification_type is not UNSET:
            field_dict["serviceQualificationType"] = service_qualification_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_order_feasibility_response_200_result_reason_code_item import GetOrderFeasibilityResponse200ResultReasonCodeItem # noqa: PLC0415
        from ..models.get_order_feasibility_response_200_result_shortfall_item import GetOrderFeasibilityResponse200ResultShortfallItem # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status")

        _shortfall = d.pop("shortfall", UNSET)
        shortfall: list[GetOrderFeasibilityResponse200ResultShortfallItem] | Unset = UNSET
        if _shortfall is not UNSET:
            shortfall = []
            for shortfall_item_data in _shortfall:
                shortfall_item = GetOrderFeasibilityResponse200ResultShortfallItem.from_dict(shortfall_item_data)



                shortfall.append(shortfall_item)


        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: list[GetOrderFeasibilityResponse200ResultReasonCodeItem] | Unset = UNSET
        if _reason_code is not UNSET:
            reason_code = []
            for reason_code_item_data in _reason_code:
                reason_code_item = GetOrderFeasibilityResponse200ResultReasonCodeItem.from_dict(reason_code_item_data)



                reason_code.append(reason_code_item)


        service_qualification_type = d.pop("serviceQualificationType", UNSET)

        get_order_feasibility_response_200_result = cls(
            status=status,
            shortfall=shortfall,
            reason_code=reason_code,
            service_qualification_type=service_qualification_type,
        )


        get_order_feasibility_response_200_result.additional_properties = d
        return get_order_feasibility_response_200_result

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
