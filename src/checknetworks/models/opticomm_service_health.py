from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_service_health_request_status import check_opticomm_service_health_request_status
from ..models.opticomm_service_health_request_status import OpticommServiceHealthRequestStatus
from ..models.opticomm_service_health_status import check_opticomm_service_health_status
from ..models.opticomm_service_health_status import OpticommServiceHealthStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_health_category import OpticommHealthCategory
  from ..models.opticomm_service_health_report import OpticommServiceHealthReport





T = TypeVar("T", bound="OpticommServiceHealth")



@_attrs_define
class OpticommServiceHealth:
    """ One service-health request: Check Networks' tracking fields around the carrier's own report. Upstream has no report
    read — reports arrive only by callback — so this read is a Check Networks extension; `serviceHealth` and
    `healthCategory` are absent until the report lands. `requestStatus` is Check Networks' own request lifecycle:
    upstream has no failure state, so a failed request is visible here rather than masquerading as InProgress.

        Attributes:
            id (str | Unset): The health report reference (OHR #). Example: OHR000000105096.
            external_id (str | Unset): Your reference for the request, when supplied on create.
            status (OpticommServiceHealthStatus | Unset):
            request_status (OpticommServiceHealthRequestStatus | Unset):
            requested_at (datetime.datetime | Unset):
            completed_at (datetime.datetime | Unset):
            service_health (OpticommServiceHealthReport | Unset): The carrier's own npis-service-health report fields, from
                the latest callback. The carrier-side correlation key is Check Networks' own and is omitted — the wrapper
                carries YOUR reference.
            health_category (list[OpticommHealthCategory] | Unset):
     """

    id: str | Unset = UNSET
    external_id: str | Unset = UNSET
    status: OpticommServiceHealthStatus | Unset = UNSET
    request_status: OpticommServiceHealthRequestStatus | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    service_health: OpticommServiceHealthReport | Unset = UNSET
    health_category: list[OpticommHealthCategory] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_health_category import OpticommHealthCategory # noqa: PLC0415
        from ..models.opticomm_service_health_report import OpticommServiceHealthReport # noqa: PLC0415
        id = self.id

        external_id = self.external_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        request_status: str | Unset = UNSET
        if not isinstance(self.request_status, Unset):
            request_status = self.request_status


        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        service_health: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_health, Unset):
            service_health = self.service_health.to_dict()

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
        if id is not UNSET:
            field_dict["id"] = id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if status is not UNSET:
            field_dict["status"] = status
        if request_status is not UNSET:
            field_dict["requestStatus"] = request_status
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if service_health is not UNSET:
            field_dict["serviceHealth"] = service_health
        if health_category is not UNSET:
            field_dict["healthCategory"] = health_category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_health_category import OpticommHealthCategory # noqa: PLC0415
        from ..models.opticomm_service_health_report import OpticommServiceHealthReport # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        external_id = d.pop("externalId", UNSET)

        _status = d.pop("status", UNSET)
        status: OpticommServiceHealthStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_opticomm_service_health_status(_status)




        _request_status = d.pop("requestStatus", UNSET)
        request_status: OpticommServiceHealthRequestStatus | Unset
        if isinstance(_request_status,  Unset):
            request_status = UNSET
        else:
            request_status = check_opticomm_service_health_request_status(_request_status)




        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        _completed_at = d.pop("completedAt", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at,  Unset):
            completed_at = UNSET
        else:
            completed_at = datetime.datetime.fromisoformat(_completed_at)




        _service_health = d.pop("serviceHealth", UNSET)
        service_health: OpticommServiceHealthReport | Unset
        if isinstance(_service_health,  Unset):
            service_health = UNSET
        else:
            service_health = OpticommServiceHealthReport.from_dict(_service_health)




        _health_category = d.pop("healthCategory", UNSET)
        health_category: list[OpticommHealthCategory] | Unset = UNSET
        if _health_category is not UNSET:
            health_category = []
            for health_category_item_data in _health_category:
                health_category_item = OpticommHealthCategory.from_dict(health_category_item_data)



                health_category.append(health_category_item)


        opticomm_service_health = cls(
            id=id,
            external_id=external_id,
            status=status,
            request_status=request_status,
            requested_at=requested_at,
            completed_at=completed_at,
            service_health=service_health,
            health_category=health_category,
        )


        opticomm_service_health.additional_properties = d
        return opticomm_service_health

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
