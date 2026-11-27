from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommServiceHealthReport")



@_attrs_define
class OpticommServiceHealthReport:
    """ The carrier's own npis-service-health report fields, from the latest callback. The carrier-side correlation key is
    Check Networks' own and is omitted — the wrapper carries YOUR reference.

        Attributes:
            id (str | Unset): The health report reference (OHR #). Example: OHR000000105096.
            oac_id (str | Unset):  Example: OAC000000250963.
            status (str | Unset):  Example: Complete.
            specification_type (str | Unset):  Example: Service Health Template.
            current_condition (str | Unset): The overall RAG roll-up. Example: Green.
     """

    id: str | Unset = UNSET
    oac_id: str | Unset = UNSET
    status: str | Unset = UNSET
    specification_type: str | Unset = UNSET
    current_condition: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        oac_id = self.oac_id

        status = self.status

        specification_type = self.specification_type

        current_condition = self.current_condition


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if oac_id is not UNSET:
            field_dict["oacId"] = oac_id
        if status is not UNSET:
            field_dict["status"] = status
        if specification_type is not UNSET:
            field_dict["specificationType"] = specification_type
        if current_condition is not UNSET:
            field_dict["currentCondition"] = current_condition

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        oac_id = d.pop("oacId", UNSET)

        status = d.pop("status", UNSET)

        specification_type = d.pop("specificationType", UNSET)

        current_condition = d.pop("currentCondition", UNSET)

        opticomm_service_health_report = cls(
            id=id,
            oac_id=oac_id,
            status=status,
            specification_type=specification_type,
            current_condition=current_condition,
        )


        opticomm_service_health_report.additional_properties = d
        return opticomm_service_health_report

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
