from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_health_status import check_service_health_status
from ..models.service_health_status import ServiceHealthStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.current_condition import CurrentCondition
  from ..models.health_category import HealthCategory
  from ..models.overview_indicator import OverviewIndicator
  from ..models.service_health_spec import ServiceHealthSpec





T = TypeVar("T", bound="ServiceHealth")



@_attrs_define
class ServiceHealth:
    """ 
        Attributes:
            status (ServiceHealthStatus | Unset): The current state of the Service Health record as per the NBN Service
                Health State model. Example: Acknowledged.
            id (str | Unset): NBN unique identifier for this Service Health record instance Example: HRI000000000000.
            avc_id (str | Unset): The AVC Service ID Example: AVC000000000000.
            href (str | Unset): href reference to the Service Health record instance Example:
                https://api.checknetworks.tools/v2/nbn/service_health/report/HRI0000000000001.
            current_condition (CurrentCondition | Unset):
            overview_indicator (OverviewIndicator | Unset):
            service_health_specification (ServiceHealthSpec | Unset):
            health_category (list[HealthCategory] | Unset):
     """

    status: ServiceHealthStatus | Unset = UNSET
    id: str | Unset = UNSET
    avc_id: str | Unset = UNSET
    href: str | Unset = UNSET
    current_condition: CurrentCondition | Unset = UNSET
    overview_indicator: OverviewIndicator | Unset = UNSET
    service_health_specification: ServiceHealthSpec | Unset = UNSET
    health_category: list[HealthCategory] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.current_condition import CurrentCondition # noqa: PLC0415
        from ..models.health_category import HealthCategory # noqa: PLC0415
        from ..models.overview_indicator import OverviewIndicator # noqa: PLC0415
        from ..models.service_health_spec import ServiceHealthSpec # noqa: PLC0415
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        id = self.id

        avc_id = self.avc_id

        href = self.href

        current_condition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_condition, Unset):
            current_condition = self.current_condition.to_dict()

        overview_indicator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.overview_indicator, Unset):
            overview_indicator = self.overview_indicator.to_dict()

        service_health_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_health_specification, Unset):
            service_health_specification = self.service_health_specification.to_dict()

        health_category: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.health_category, Unset):
            health_category = []
            for health_category_item_data in self.health_category:
                health_category_item = health_category_item_data.to_dict()
                health_category.append(health_category_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if id is not UNSET:
            field_dict["id"] = id
        if avc_id is not UNSET:
            field_dict["avcId"] = avc_id
        if href is not UNSET:
            field_dict["href"] = href
        if current_condition is not UNSET:
            field_dict["currentCondition"] = current_condition
        if overview_indicator is not UNSET:
            field_dict["overviewIndicator"] = overview_indicator
        if service_health_specification is not UNSET:
            field_dict["serviceHealthSpecification"] = service_health_specification
        if health_category is not UNSET:
            field_dict["healthCategory"] = health_category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.current_condition import CurrentCondition # noqa: PLC0415
        from ..models.health_category import HealthCategory # noqa: PLC0415
        from ..models.overview_indicator import OverviewIndicator # noqa: PLC0415
        from ..models.service_health_spec import ServiceHealthSpec # noqa: PLC0415
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ServiceHealthStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_service_health_status(_status)




        id = d.pop("id", UNSET)

        avc_id = d.pop("avcId", UNSET)

        href = d.pop("href", UNSET)

        _current_condition = d.pop("currentCondition", UNSET)
        current_condition: CurrentCondition | Unset
        if isinstance(_current_condition,  Unset):
            current_condition = UNSET
        else:
            current_condition = CurrentCondition.from_dict(_current_condition)




        _overview_indicator = d.pop("overviewIndicator", UNSET)
        overview_indicator: OverviewIndicator | Unset
        if isinstance(_overview_indicator,  Unset):
            overview_indicator = UNSET
        else:
            overview_indicator = OverviewIndicator.from_dict(_overview_indicator)




        _service_health_specification = d.pop("serviceHealthSpecification", UNSET)
        service_health_specification: ServiceHealthSpec | Unset
        if isinstance(_service_health_specification,  Unset):
            service_health_specification = UNSET
        else:
            service_health_specification = ServiceHealthSpec.from_dict(_service_health_specification)




        _health_category = d.pop("healthCategory", UNSET)
        health_category: list[HealthCategory] | Unset = UNSET
        if _health_category is not UNSET:
            health_category = []
            for health_category_item_data in _health_category:
                health_category_item = HealthCategory.from_dict(health_category_item_data)



                health_category.append(health_category_item)


        service_health = cls(
            status=status,
            id=id,
            avc_id=avc_id,
            href=href,
            current_condition=current_condition,
            overview_indicator=overview_indicator,
            service_health_specification=service_health_specification,
            health_category=health_category,
        )


        service_health.additional_properties = d
        return service_health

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
