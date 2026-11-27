from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.resource_planning_speed_equipment_upgrade_eligibility_status import ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus





T = TypeVar("T", bound="ResourcePlanningSpeedEquipmentUpgrade")



@_attrs_define
class ResourcePlanningSpeedEquipmentUpgrade:
    """ Speed Equipment Upgrade (SEU) eligibility and maximum speed tier.

        Attributes:
            eligibility_status (ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus | Unset): SEU eligibility status.
            max_speed_tier (str | Unset): Maximum speed tier the location can be offered (e.g. 2000/500 Mbps).
            rto_date (str | Unset): Ready-To-Order date for the upgrade.
     """

    eligibility_status: ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus | Unset = UNSET
    max_speed_tier: str | Unset = UNSET
    rto_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.resource_planning_speed_equipment_upgrade_eligibility_status import ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus # noqa: PLC0415
        eligibility_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.eligibility_status, Unset):
            eligibility_status = self.eligibility_status.to_dict()

        max_speed_tier = self.max_speed_tier

        rto_date = self.rto_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if eligibility_status is not UNSET:
            field_dict["eligibilityStatus"] = eligibility_status
        if max_speed_tier is not UNSET:
            field_dict["maxSpeedTier"] = max_speed_tier
        if rto_date is not UNSET:
            field_dict["RTODate"] = rto_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_planning_speed_equipment_upgrade_eligibility_status import ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus # noqa: PLC0415
        d = dict(src_dict)
        _eligibility_status = d.pop("eligibilityStatus", UNSET)
        eligibility_status: ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus | Unset
        if isinstance(_eligibility_status,  Unset):
            eligibility_status = UNSET
        else:
            eligibility_status = ResourcePlanningSpeedEquipmentUpgradeEligibilityStatus.from_dict(_eligibility_status)




        max_speed_tier = d.pop("maxSpeedTier", UNSET)

        rto_date = d.pop("RTODate", UNSET)

        resource_planning_speed_equipment_upgrade = cls(
            eligibility_status=eligibility_status,
            max_speed_tier=max_speed_tier,
            rto_date=rto_date,
        )


        resource_planning_speed_equipment_upgrade.additional_properties = d
        return resource_planning_speed_equipment_upgrade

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
