from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_qualification_resources_item_type import check_data_service_qualification_resources_item_type
from ..models.data_service_qualification_resources_item_type import DataServiceQualificationResourcesItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DataServiceQualificationResourcesItem")



@_attrs_define
class DataServiceQualificationResourcesItem:
    """ 
        Attributes:
            type_ (DataServiceQualificationResourcesItemType):
            id (str):  Example: 1-UNI-D1.
            status (str): A port is `Free` or `Used`. A copper pair is `Line In Use`, which means a service runs on it, or
                `Line Not In Use`, which means it is a spare pair. These are nbn's own words. Example: Used.
            install_fee_applies (bool | Unset): Copper pairs only. True when a subsequent installation charge applies to
                activating this pair.
            service_id_match (bool | Unset): Present on NBN Service Transfer queries. It is true on the one resource that
                carries the `serviceRef` you supplied.
     """

    type_: DataServiceQualificationResourcesItemType
    id: str
    status: str
    install_fee_applies: bool | Unset = UNSET
    service_id_match: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id = self.id

        status = self.status

        install_fee_applies = self.install_fee_applies

        service_id_match = self.service_id_match


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "id": id,
            "status": status,
        })
        if install_fee_applies is not UNSET:
            field_dict["installFeeApplies"] = install_fee_applies
        if service_id_match is not UNSET:
            field_dict["serviceIdMatch"] = service_id_match

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_data_service_qualification_resources_item_type(d.pop("type"))




        id = d.pop("id")

        status = d.pop("status")

        install_fee_applies = d.pop("installFeeApplies", UNSET)

        service_id_match = d.pop("serviceIdMatch", UNSET)

        data_service_qualification_resources_item = cls(
            type_=type_,
            id=id,
            status=status,
            install_fee_applies=install_fee_applies,
            service_id_match=service_id_match,
        )


        data_service_qualification_resources_item.additional_properties = d
        return data_service_qualification_resources_item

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
