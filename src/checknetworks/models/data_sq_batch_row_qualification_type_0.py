from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_sq_batch_row_qualification_type_0_network import check_data_sq_batch_row_qualification_type_0_network
from ..models.data_sq_batch_row_qualification_type_0_network import DataSqBatchRowQualificationType0Network
from typing import cast






T = TypeVar("T", bound="DataSqBatchRowQualificationType0")



@_attrs_define
class DataSqBatchRowQualificationType0:
    """ The row's qualification summary, once it resolves to a location. It uses the field names of `GET /data/sq/{locId}`.
    Follow `href` for the full qualification. Null until then, and for an unresolved row.

        Attributes:
            id (str): The location id (LOC… or OPC…). Example: LOC000000000001.
            href (str): URL of this location's full qualification. Example:
                https://api.checknetworks.tools/v2/data/sq/LOC000000000001.
            network (DataSqBatchRowQualificationType0Network):
            serviceable (bool):
            service_class (int | None):
            primary_access_tech (None | str):  Example: FTTP.
     """

    id: str
    href: str
    network: DataSqBatchRowQualificationType0Network
    serviceable: bool
    service_class: int | None
    primary_access_tech: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        network: str = self.network

        serviceable = self.serviceable

        service_class: int | None
        service_class = self.service_class

        primary_access_tech: None | str
        primary_access_tech = self.primary_access_tech


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "network": network,
            "serviceable": serviceable,
            "serviceClass": service_class,
            "primaryAccessTech": primary_access_tech,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        network = check_data_sq_batch_row_qualification_type_0_network(d.pop("network"))




        serviceable = d.pop("serviceable")

        def _parse_service_class(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        service_class = _parse_service_class(d.pop("serviceClass"))


        def _parse_primary_access_tech(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        primary_access_tech = _parse_primary_access_tech(d.pop("primaryAccessTech"))


        data_sq_batch_row_qualification_type_0 = cls(
            id=id,
            href=href,
            network=network,
            serviceable=serviceable,
            service_class=service_class,
            primary_access_tech=primary_access_tech,
        )


        data_sq_batch_row_qualification_type_0.additional_properties = d
        return data_sq_batch_row_qualification_type_0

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
