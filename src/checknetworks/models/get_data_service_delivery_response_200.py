from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_delivery import DataServiceDelivery





T = TypeVar("T", bound="GetDataServiceDeliveryResponse200")



@_attrs_define
class GetDataServiceDeliveryResponse200:
    """ 
        Attributes:
            result (DataServiceDelivery | Unset): Where a data service is delivered. `internet`: it ends on our network with
                our addresses. `layer2`: it is handed off on one of your interconnects, on `tag`. `network` (not available yet,
                with private networks): it is a site of one of your private networks. `none`: delivered at layer 2 but nowhere
                yet, as a site removed from its network leaves it. `carrier`: bought at layer 3, so the carrier delivers it and
                it can't be moved.
     """

    result: DataServiceDelivery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: DataServiceDelivery | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = DataServiceDelivery.from_dict(_result)




        get_data_service_delivery_response_200 = cls(
            result=result,
        )


        get_data_service_delivery_response_200.additional_properties = d
        return get_data_service_delivery_response_200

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
