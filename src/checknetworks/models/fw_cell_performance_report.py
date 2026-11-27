from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.fw_cell_information import FWCellInformation
  from ..models.fw_location import FWLocation
  from ..models.fw_related_resource import FWRelatedResource





T = TypeVar("T", bound="FWCellPerformanceReport")



@_attrs_define
class FWCellPerformanceReport:
    """ 
        Attributes:
            location (FWLocation):
            related_resource (FWRelatedResource | Unset):
            cell_information (list[FWCellInformation] | Unset):
     """

    location: FWLocation
    related_resource: FWRelatedResource | Unset = UNSET
    cell_information: list[FWCellInformation] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fw_cell_information import FWCellInformation # noqa: PLC0415
        from ..models.fw_location import FWLocation # noqa: PLC0415
        from ..models.fw_related_resource import FWRelatedResource # noqa: PLC0415
        location = self.location.to_dict()

        related_resource: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_resource, Unset):
            related_resource = self.related_resource.to_dict()

        cell_information: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cell_information, Unset):
            cell_information = []
            for cell_information_item_data in self.cell_information:
                cell_information_item = cell_information_item_data.to_dict()
                cell_information.append(cell_information_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "location": location,
        })
        if related_resource is not UNSET:
            field_dict["relatedResource"] = related_resource
        if cell_information is not UNSET:
            field_dict["cellInformation"] = cell_information

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fw_cell_information import FWCellInformation # noqa: PLC0415
        from ..models.fw_location import FWLocation # noqa: PLC0415
        from ..models.fw_related_resource import FWRelatedResource # noqa: PLC0415
        d = dict(src_dict)
        location = FWLocation.from_dict(d.pop("location"))




        _related_resource = d.pop("relatedResource", UNSET)
        related_resource: FWRelatedResource | Unset
        if isinstance(_related_resource,  Unset):
            related_resource = UNSET
        else:
            related_resource = FWRelatedResource.from_dict(_related_resource)




        _cell_information = d.pop("cellInformation", UNSET)
        cell_information: list[FWCellInformation] | Unset = UNSET
        if _cell_information is not UNSET:
            cell_information = []
            for cell_information_item_data in _cell_information:
                cell_information_item = FWCellInformation.from_dict(cell_information_item_data)



                cell_information.append(cell_information_item)


        fw_cell_performance_report = cls(
            location=location,
            related_resource=related_resource,
            cell_information=cell_information,
        )


        fw_cell_performance_report.additional_properties = d
        return fw_cell_performance_report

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
