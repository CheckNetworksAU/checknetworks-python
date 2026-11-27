from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_radius_not_checked_source import check_data_radius_not_checked_source
from ..models.data_radius_not_checked_source import DataRadiusNotCheckedSource
from ..models.data_radius_not_checked_status import check_data_radius_not_checked_status
from ..models.data_radius_not_checked_status import DataRadiusNotCheckedStatus
from typing import cast






T = TypeVar("T", bound="DataRadiusNotChecked")



@_attrs_define
class DataRadiusNotChecked:
    """ The service is on Opticomm's RADIUS and no session check is held for it. Reading never asks Opticomm: ask for a
    check with `POST /data/radius/{ref}/session-check`, then read again once it completes.

        Attributes:
            id (str):  Example: USR123456789011.
            source (DataRadiusNotCheckedSource):
            status (DataRadiusNotCheckedStatus):
            retrieved_at (None):  Default: None.
            message (str):  Example: This session has not been checked at Opticomm recently. Ask for a check with POST
                /data/radius/{ref}/session-check, then read it here once it completes..
     """

    id: str
    source: DataRadiusNotCheckedSource
    status: DataRadiusNotCheckedStatus
    message: str
    retrieved_at: None = None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str = self.source

        status: str = self.status

        retrieved_at = self.retrieved_at

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "source": source,
            "status": status,
            "retrievedAt": retrieved_at,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        source = check_data_radius_not_checked_source(d.pop("source"))




        status = check_data_radius_not_checked_status(d.pop("status"))




        retrieved_at = d.pop("retrievedAt")

        message = d.pop("message")

        data_radius_not_checked = cls(
            id=id,
            source=source,
            status=status,
            retrieved_at=retrieved_at,
            message=message,
        )


        data_radius_not_checked.additional_properties = d
        return data_radius_not_checked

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
