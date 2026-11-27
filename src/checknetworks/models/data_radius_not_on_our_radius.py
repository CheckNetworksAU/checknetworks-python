from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_radius_not_on_our_radius_source import check_data_radius_not_on_our_radius_source
from ..models.data_radius_not_on_our_radius_source import DataRadiusNotOnOurRadiusSource
from ..models.data_radius_not_on_our_radius_status import check_data_radius_not_on_our_radius_status
from ..models.data_radius_not_on_our_radius_status import DataRadiusNotOnOurRadiusStatus
from typing import cast






T = TypeVar("T", bound="DataRadiusNotOnOurRadius")



@_attrs_define
class DataRadiusNotOnOurRadius:
    """ The service is handed to you at layer 2 on your interconnect and never logs on to our RADIUS. There is no session
    here to read, so it is neither online nor offline.

        Attributes:
            id (str):  Example: USR123456789011.
            source (DataRadiusNotOnOurRadiusSource):
            status (DataRadiusNotOnOurRadiusStatus):
            message (str):  Example: This service is handed to you at layer 2 on your interconnect and never logs on to our
                RADIUS, so we hold no session for it..
     """

    id: str
    source: DataRadiusNotOnOurRadiusSource
    status: DataRadiusNotOnOurRadiusStatus
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str = self.source

        status: str = self.status

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "source": source,
            "status": status,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        source = check_data_radius_not_on_our_radius_source(d.pop("source"))




        status = check_data_radius_not_on_our_radius_status(d.pop("status"))




        message = d.pop("message")

        data_radius_not_on_our_radius = cls(
            id=id,
            source=source,
            status=status,
            message=message,
        )


        data_radius_not_on_our_radius.additional_properties = d
        return data_radius_not_on_our_radius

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
