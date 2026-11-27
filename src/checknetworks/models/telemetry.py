from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.telemetry_category import TelemetryCategory
  from ..models.telemetry_collection_period import TelemetryCollectionPeriod
  from ..models.telemetry_related_service import TelemetryRelatedService
  from ..models.telemetry_specification import TelemetrySpecification





T = TypeVar("T", bound="Telemetry")



@_attrs_define
class Telemetry:
    """ 
        Attributes:
            id (str): The AVC ID of the service being checked Example: AVC000000000000.
            href (str | Unset): href reference to the Telemetry record instance Example:
                https://api.checknetworks.tools/v2/nbn/service_health/service/AVC0000000000001/telemetry.
            service_health_specification (TelemetrySpecification | Unset):
            telemetry_category (list[TelemetryCategory] | Unset):
            related_service (TelemetryRelatedService | Unset):
            collection_period (TelemetryCollectionPeriod | Unset):
     """

    id: str
    href: str | Unset = UNSET
    service_health_specification: TelemetrySpecification | Unset = UNSET
    telemetry_category: list[TelemetryCategory] | Unset = UNSET
    related_service: TelemetryRelatedService | Unset = UNSET
    collection_period: TelemetryCollectionPeriod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.telemetry_category import TelemetryCategory # noqa: PLC0415
        from ..models.telemetry_collection_period import TelemetryCollectionPeriod # noqa: PLC0415
        from ..models.telemetry_related_service import TelemetryRelatedService # noqa: PLC0415
        from ..models.telemetry_specification import TelemetrySpecification # noqa: PLC0415
        id = self.id

        href = self.href

        service_health_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_health_specification, Unset):
            service_health_specification = self.service_health_specification.to_dict()

        telemetry_category: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.telemetry_category, Unset):
            telemetry_category = []
            for telemetry_category_item_data in self.telemetry_category:
                telemetry_category_item = telemetry_category_item_data.to_dict()
                telemetry_category.append(telemetry_category_item)



        related_service: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_service, Unset):
            related_service = self.related_service.to_dict()

        collection_period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.collection_period, Unset):
            collection_period = self.collection_period.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if href is not UNSET:
            field_dict["href"] = href
        if service_health_specification is not UNSET:
            field_dict["serviceHealthSpecification"] = service_health_specification
        if telemetry_category is not UNSET:
            field_dict["telemetryCategory"] = telemetry_category
        if related_service is not UNSET:
            field_dict["relatedService"] = related_service
        if collection_period is not UNSET:
            field_dict["collectionPeriod"] = collection_period

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.telemetry_category import TelemetryCategory # noqa: PLC0415
        from ..models.telemetry_collection_period import TelemetryCollectionPeriod # noqa: PLC0415
        from ..models.telemetry_related_service import TelemetryRelatedService # noqa: PLC0415
        from ..models.telemetry_specification import TelemetrySpecification # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href", UNSET)

        _service_health_specification = d.pop("serviceHealthSpecification", UNSET)
        service_health_specification: TelemetrySpecification | Unset
        if isinstance(_service_health_specification,  Unset):
            service_health_specification = UNSET
        else:
            service_health_specification = TelemetrySpecification.from_dict(_service_health_specification)




        _telemetry_category = d.pop("telemetryCategory", UNSET)
        telemetry_category: list[TelemetryCategory] | Unset = UNSET
        if _telemetry_category is not UNSET:
            telemetry_category = []
            for telemetry_category_item_data in _telemetry_category:
                telemetry_category_item = TelemetryCategory.from_dict(telemetry_category_item_data)



                telemetry_category.append(telemetry_category_item)


        _related_service = d.pop("relatedService", UNSET)
        related_service: TelemetryRelatedService | Unset
        if isinstance(_related_service,  Unset):
            related_service = UNSET
        else:
            related_service = TelemetryRelatedService.from_dict(_related_service)




        _collection_period = d.pop("collectionPeriod", UNSET)
        collection_period: TelemetryCollectionPeriod | Unset
        if isinstance(_collection_period,  Unset):
            collection_period = UNSET
        else:
            collection_period = TelemetryCollectionPeriod.from_dict(_collection_period)




        telemetry = cls(
            id=id,
            href=href,
            service_health_specification=service_health_specification,
            telemetry_category=telemetry_category,
            related_service=related_service,
            collection_period=collection_period,
        )


        telemetry.additional_properties = d
        return telemetry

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
