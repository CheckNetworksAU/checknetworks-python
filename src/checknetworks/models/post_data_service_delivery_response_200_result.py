from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_delivery import DataServiceDelivery





T = TypeVar("T", bound="PostDataServiceDeliveryResponse200Result")



@_attrs_define
class PostDataServiceDeliveryResponse200Result:
    """ 
        Attributes:
            service_id (str):  Example: PRI000123456789.
            from_ (DataServiceDelivery): Where a data service is delivered. `internet`: it ends on our network with our
                addresses. `layer2`: it is handed off on one of your interconnects, on `tag`. `network` (not available yet, with
                private networks): it is a site of one of your private networks. `none`: delivered at layer 2 but nowhere yet,
                as a site removed from its network leaves it. `carrier`: bought at layer 3, so the carrier delivers it and it
                can't be moved.
            to (DataServiceDelivery): Where a data service is delivered. `internet`: it ends on our network with our
                addresses. `layer2`: it is handed off on one of your interconnects, on `tag`. `network` (not available yet, with
                private networks): it is a site of one of your private networks. `none`: delivered at layer 2 but nowhere yet,
                as a site removed from its network leaves it. `carrier`: bought at layer 3, so the carrier delivers it and it
                can't be moved.
            applied (bool): True when the move was made; false for a preview, or a move to where the service already is.
            effects (list[str]): What the move does, in words, in order.
     """

    service_id: str
    from_: DataServiceDelivery
    to: DataServiceDelivery
    applied: bool
    effects: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        service_id = self.service_id

        from_ = self.from_.to_dict()

        to = self.to.to_dict()

        applied = self.applied

        effects = self.effects




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "from": from_,
            "to": to,
            "applied": applied,
            "effects": effects,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        from_ = DataServiceDelivery.from_dict(d.pop("from"))




        to = DataServiceDelivery.from_dict(d.pop("to"))




        applied = d.pop("applied")

        effects = cast(list[str], d.pop("effects"))


        post_data_service_delivery_response_200_result = cls(
            service_id=service_id,
            from_=from_,
            to=to,
            applied=applied,
            effects=effects,
        )


        post_data_service_delivery_response_200_result.additional_properties = d
        return post_data_service_delivery_response_200_result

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
