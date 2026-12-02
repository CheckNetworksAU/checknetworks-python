from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_suspension_result_result_status import check_data_service_suspension_result_result_status
from ..models.data_service_suspension_result_result_status import DataServiceSuspensionResultResultStatus
from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_suspension import DataServiceSuspension





T = TypeVar("T", bound="DataServiceSuspensionResultResult")



@_attrs_define
class DataServiceSuspensionResultResult:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            status (DataServiceSuspensionResultResultStatus): Where the service is up to. A resumed service still suspended
                for an unpaid account reads Suspended.
            suspension (DataServiceSuspension): Whether you can suspend or resume the service, and the suspension on it now.
                You can suspend a service only where Check Networks runs its sign-in. On any other service `offered` is false
                and `notOfferedReason` says why.
     """

    id: str
    status: DataServiceSuspensionResultResultStatus
    suspension: DataServiceSuspension
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_suspension import DataServiceSuspension # noqa: PLC0415
        id = self.id

        status: str = self.status

        suspension = self.suspension.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "suspension": suspension,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_suspension import DataServiceSuspension # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        status = check_data_service_suspension_result_result_status(d.pop("status"))




        suspension = DataServiceSuspension.from_dict(d.pop("suspension"))




        data_service_suspension_result_result = cls(
            id=id,
            status=status,
            suspension=suspension,
        )


        data_service_suspension_result_result.additional_properties = d
        return data_service_suspension_result_result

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
