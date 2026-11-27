from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.fw_backhaul_upgrade_info import FWBackhaulUpgradeInfo
  from ..models.fw_cell_upgrade_info import FWCellUpgradeInfo
  from ..models.fw_service import FWService
  from ..models.related_cell_group import RelatedCellGroup





T = TypeVar("T", bound="FWCellInformation")



@_attrs_define
class FWCellInformation:
    """ 
        Attributes:
            id (str | Unset): Unique Cell ID assigned by NBN. For Service Class 5 locations this will be the predicted Cell
                ID.
            site_name (str | Unset): Site name for the base station. For Service Class 5 locations this will be the
                predicted site name.
            category (str | Unset): The type of cell.
                Valid values:
                - "Predicted" (service class 5).
                - "Serving" (service class 6).
            wireless_serving_area (str | Unset): This is the Fixed Wireless Network nodes in a specific area connected via a
                backhaul network to a fibre access node. This field is only applicable for service class 6.
            average_busy_hour_throughput_category (str | Unset): Identifies the Average 30 Day Downlink Throughput category
                of the cells during busy hour. When the value is 'less than 3Mbps' or '3 Mbps to less than 6 Mbps', then either
                a Forecast Date or Comment will be provided. When the value is 'Above 6 Mbps', then no Forecast Date or Comment
                will be provided.
            priority_link (str | Unset): Indicated whether the cell is connected via a priority upgrade link. Valid values:
                Yes, No, Upgrade. When the value is No, forecastDate and comment is not required. However, when the link is an
                upgrade, the upgrade has been completed but the link is still reporting an Average 28 Day Busy Hour Link Packet
                Loss of 0.25% or greater (typically due to the 28 day average not yet reflecting the post-upgrade link
                performance).
            cell_upgrade_info (FWCellUpgradeInfo | Unset):
            backhaul_upgrade_info (FWBackhaulUpgradeInfo | Unset):
            service (FWService | Unset):
            related_cell_group (RelatedCellGroup | Unset):
     """

    id: str | Unset = UNSET
    site_name: str | Unset = UNSET
    category: str | Unset = UNSET
    wireless_serving_area: str | Unset = UNSET
    average_busy_hour_throughput_category: str | Unset = UNSET
    priority_link: str | Unset = UNSET
    cell_upgrade_info: FWCellUpgradeInfo | Unset = UNSET
    backhaul_upgrade_info: FWBackhaulUpgradeInfo | Unset = UNSET
    service: FWService | Unset = UNSET
    related_cell_group: RelatedCellGroup | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fw_backhaul_upgrade_info import FWBackhaulUpgradeInfo # noqa: PLC0415
        from ..models.fw_cell_upgrade_info import FWCellUpgradeInfo # noqa: PLC0415
        from ..models.fw_service import FWService # noqa: PLC0415
        from ..models.related_cell_group import RelatedCellGroup # noqa: PLC0415
        id = self.id

        site_name = self.site_name

        category = self.category

        wireless_serving_area = self.wireless_serving_area

        average_busy_hour_throughput_category = self.average_busy_hour_throughput_category

        priority_link = self.priority_link

        cell_upgrade_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cell_upgrade_info, Unset):
            cell_upgrade_info = self.cell_upgrade_info.to_dict()

        backhaul_upgrade_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backhaul_upgrade_info, Unset):
            backhaul_upgrade_info = self.backhaul_upgrade_info.to_dict()

        service: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service, Unset):
            service = self.service.to_dict()

        related_cell_group: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_cell_group, Unset):
            related_cell_group = self.related_cell_group.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if site_name is not UNSET:
            field_dict["siteName"] = site_name
        if category is not UNSET:
            field_dict["category"] = category
        if wireless_serving_area is not UNSET:
            field_dict["wirelessServingArea"] = wireless_serving_area
        if average_busy_hour_throughput_category is not UNSET:
            field_dict["averageBusyHourThroughputCategory"] = average_busy_hour_throughput_category
        if priority_link is not UNSET:
            field_dict["priorityLink"] = priority_link
        if cell_upgrade_info is not UNSET:
            field_dict["cellUpgradeInfo"] = cell_upgrade_info
        if backhaul_upgrade_info is not UNSET:
            field_dict["backhaulUpgradeInfo"] = backhaul_upgrade_info
        if service is not UNSET:
            field_dict["service"] = service
        if related_cell_group is not UNSET:
            field_dict["relatedCellGroup"] = related_cell_group

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fw_backhaul_upgrade_info import FWBackhaulUpgradeInfo # noqa: PLC0415
        from ..models.fw_cell_upgrade_info import FWCellUpgradeInfo # noqa: PLC0415
        from ..models.fw_service import FWService # noqa: PLC0415
        from ..models.related_cell_group import RelatedCellGroup # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        site_name = d.pop("siteName", UNSET)

        category = d.pop("category", UNSET)

        wireless_serving_area = d.pop("wirelessServingArea", UNSET)

        average_busy_hour_throughput_category = d.pop("averageBusyHourThroughputCategory", UNSET)

        priority_link = d.pop("priorityLink", UNSET)

        _cell_upgrade_info = d.pop("cellUpgradeInfo", UNSET)
        cell_upgrade_info: FWCellUpgradeInfo | Unset
        if isinstance(_cell_upgrade_info,  Unset):
            cell_upgrade_info = UNSET
        else:
            cell_upgrade_info = FWCellUpgradeInfo.from_dict(_cell_upgrade_info)




        _backhaul_upgrade_info = d.pop("backhaulUpgradeInfo", UNSET)
        backhaul_upgrade_info: FWBackhaulUpgradeInfo | Unset
        if isinstance(_backhaul_upgrade_info,  Unset):
            backhaul_upgrade_info = UNSET
        else:
            backhaul_upgrade_info = FWBackhaulUpgradeInfo.from_dict(_backhaul_upgrade_info)




        _service = d.pop("service", UNSET)
        service: FWService | Unset
        if isinstance(_service,  Unset):
            service = UNSET
        else:
            service = FWService.from_dict(_service)




        _related_cell_group = d.pop("relatedCellGroup", UNSET)
        related_cell_group: RelatedCellGroup | Unset
        if isinstance(_related_cell_group,  Unset):
            related_cell_group = UNSET
        else:
            related_cell_group = RelatedCellGroup.from_dict(_related_cell_group)




        fw_cell_information = cls(
            id=id,
            site_name=site_name,
            category=category,
            wireless_serving_area=wireless_serving_area,
            average_busy_hour_throughput_category=average_busy_hour_throughput_category,
            priority_link=priority_link,
            cell_upgrade_info=cell_upgrade_info,
            backhaul_upgrade_info=backhaul_upgrade_info,
            service=service,
            related_cell_group=related_cell_group,
        )


        fw_cell_information.additional_properties = d
        return fw_cell_information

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
