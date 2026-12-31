from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.enterprise_ethernet_order import EnterpriseEthernetOrder





T = TypeVar("T", bound="PostEnterpriseEthernetBuildCostApproveResponse200")



@_attrs_define
class PostEnterpriseEthernetBuildCostApproveResponse200:
    """ 
        Attributes:
            result (EnterpriseEthernetOrder): An NBN Enterprise Ethernet order, placed on one of your in-date quotes. Our
                staff accept it and place it with the carrier; from then on `carrier` holds what the carrier tells us, read
                every fifteen minutes. When the carrier completes it, the service is made for `endUser` and billing starts on
                the product it was priced on, for `term` months.
     """

    result: EnterpriseEthernetOrder
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.enterprise_ethernet_order import EnterpriseEthernetOrder # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_ethernet_order import EnterpriseEthernetOrder # noqa: PLC0415
        d = dict(src_dict)
        result = EnterpriseEthernetOrder.from_dict(d.pop("result"))




        post_enterprise_ethernet_build_cost_approve_response_200 = cls(
            result=result,
        )


        post_enterprise_ethernet_build_cost_approve_response_200.additional_properties = d
        return post_enterprise_ethernet_build_cost_approve_response_200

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
