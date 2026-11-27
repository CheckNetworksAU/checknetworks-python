from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.resource_planning_ee_features import ResourcePlanningEEFeatures
  from ..models.resource_planning_location_connection_details import ResourcePlanningLocationConnectionDetails
  from ..models.resource_planning_nbn_identifiers_item import ResourcePlanningNbnIdentifiersItem
  from ..models.resource_planning_related_place import ResourcePlanningRelatedPlace
  from ..models.resource_planning_speed_equipment_upgrade import ResourcePlanningSpeedEquipmentUpgrade
  from ..models.resource_planning_supporting_related_location_features import ResourcePlanningSupportingRelatedLocationFeatures
  from ..models.resource_planning_supporting_resource import ResourcePlanningSupportingResource





T = TypeVar("T", bound="ResourcePlanning")



@_attrs_define
class ResourcePlanning:
    """ Change of Access Technology (COAT) status for an nbn™ location. It holds the current access technology, the planned
    technology flip, and related planning data.

        Attributes:
            id (str | Unset): nbn™ Location reference (LOC…) this report is for.
            change_date (str | Unset): Date the access-technology change took (or will take) effect.
            changeover_end_date (str | Unset): End date of the technology changeover window.
            current_access_technology (str | Unset): The access technology currently in place at the location (e.g. Fibre).
            last_updated (datetime.datetime | Unset): Time this planning record was last updated by nbn™.
            location_connection_details (ResourcePlanningLocationConnectionDetails | Unset): Connection status and key
                service dates for the location.
            nbn_identifiers (list[ResourcePlanningNbnIdentifiersItem] | Unset): nbn™ network identifiers associated with the
                location (CSA, POI, GNAF, etc.).
            related_place (ResourcePlanningRelatedPlace | Unset): The geographic address / place the location resolves to.
            service_class (str | Unset): nbn™ service class for the location.
            service_class_description (str | Unset): Human-readable description of the service class.
            service_level_region (str | Unset): Service-level region (e.g. MAJOR RURAL).
            service_type (str | Unset): Service type (e.g. Brownfields FIBRE).
            speed_equipment_upgrade (ResourcePlanningSpeedEquipmentUpgrade | Unset): Speed Equipment Upgrade (SEU)
                eligibility and maximum speed tier.
            status (str | Unset): Overall COAT status (e.g. TechnologyChangeCompleted).
            supporting_related_location_features (ResourcePlanningSupportingRelatedLocationFeatures | Unset): Location
                attributes relevant to planning (premise type, land use, flags).
            supporting_resource (ResourcePlanningSupportingResource | Unset): The NTD / supporting resource at the location.
            technology_flip_descriptor (str | Unset): Descriptor of the technology-flip activity driving the change.
            coat_name (str | Unset): COAT programme name (e.g. nbn-initiated).
            ee_features (ResourcePlanningEEFeatures | Unset): Enterprise Ethernet fibre-build features for the location.
            tc2calr (str | Unset): TC2 Committed Access Line Rate (e.g. 20/20).
            tc4calr (str | Unset): TC4 Committed Access Line Rate (e.g. 50/20).
     """

    id: str | Unset = UNSET
    change_date: str | Unset = UNSET
    changeover_end_date: str | Unset = UNSET
    current_access_technology: str | Unset = UNSET
    last_updated: datetime.datetime | Unset = UNSET
    location_connection_details: ResourcePlanningLocationConnectionDetails | Unset = UNSET
    nbn_identifiers: list[ResourcePlanningNbnIdentifiersItem] | Unset = UNSET
    related_place: ResourcePlanningRelatedPlace | Unset = UNSET
    service_class: str | Unset = UNSET
    service_class_description: str | Unset = UNSET
    service_level_region: str | Unset = UNSET
    service_type: str | Unset = UNSET
    speed_equipment_upgrade: ResourcePlanningSpeedEquipmentUpgrade | Unset = UNSET
    status: str | Unset = UNSET
    supporting_related_location_features: ResourcePlanningSupportingRelatedLocationFeatures | Unset = UNSET
    supporting_resource: ResourcePlanningSupportingResource | Unset = UNSET
    technology_flip_descriptor: str | Unset = UNSET
    coat_name: str | Unset = UNSET
    ee_features: ResourcePlanningEEFeatures | Unset = UNSET
    tc2calr: str | Unset = UNSET
    tc4calr: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.resource_planning_ee_features import ResourcePlanningEEFeatures # noqa: PLC0415
        from ..models.resource_planning_location_connection_details import ResourcePlanningLocationConnectionDetails # noqa: PLC0415
        from ..models.resource_planning_nbn_identifiers_item import ResourcePlanningNbnIdentifiersItem # noqa: PLC0415
        from ..models.resource_planning_related_place import ResourcePlanningRelatedPlace # noqa: PLC0415
        from ..models.resource_planning_speed_equipment_upgrade import ResourcePlanningSpeedEquipmentUpgrade # noqa: PLC0415
        from ..models.resource_planning_supporting_related_location_features import ResourcePlanningSupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.resource_planning_supporting_resource import ResourcePlanningSupportingResource # noqa: PLC0415
        id = self.id

        change_date = self.change_date

        changeover_end_date = self.changeover_end_date

        current_access_technology = self.current_access_technology

        last_updated: str | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.isoformat()

        location_connection_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location_connection_details, Unset):
            location_connection_details = self.location_connection_details.to_dict()

        nbn_identifiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nbn_identifiers, Unset):
            nbn_identifiers = []
            for nbn_identifiers_item_data in self.nbn_identifiers:
                nbn_identifiers_item = nbn_identifiers_item_data.to_dict()
                nbn_identifiers.append(nbn_identifiers_item)



        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        service_class = self.service_class

        service_class_description = self.service_class_description

        service_level_region = self.service_level_region

        service_type = self.service_type

        speed_equipment_upgrade: dict[str, Any] | Unset = UNSET
        if not isinstance(self.speed_equipment_upgrade, Unset):
            speed_equipment_upgrade = self.speed_equipment_upgrade.to_dict()

        status = self.status

        supporting_related_location_features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_related_location_features, Unset):
            supporting_related_location_features = self.supporting_related_location_features.to_dict()

        supporting_resource: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_resource, Unset):
            supporting_resource = self.supporting_resource.to_dict()

        technology_flip_descriptor = self.technology_flip_descriptor

        coat_name = self.coat_name

        ee_features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ee_features, Unset):
            ee_features = self.ee_features.to_dict()

        tc2calr = self.tc2calr

        tc4calr = self.tc4calr


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if change_date is not UNSET:
            field_dict["changeDate"] = change_date
        if changeover_end_date is not UNSET:
            field_dict["changeoverEndDate"] = changeover_end_date
        if current_access_technology is not UNSET:
            field_dict["currentAccessTechnology"] = current_access_technology
        if last_updated is not UNSET:
            field_dict["lastUpdated"] = last_updated
        if location_connection_details is not UNSET:
            field_dict["locationConnectionDetails"] = location_connection_details
        if nbn_identifiers is not UNSET:
            field_dict["nbnIdentifiers"] = nbn_identifiers
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if service_class is not UNSET:
            field_dict["serviceClass"] = service_class
        if service_class_description is not UNSET:
            field_dict["serviceClassDescription"] = service_class_description
        if service_level_region is not UNSET:
            field_dict["serviceLevelRegion"] = service_level_region
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if speed_equipment_upgrade is not UNSET:
            field_dict["speedEquipmentUpgrade"] = speed_equipment_upgrade
        if status is not UNSET:
            field_dict["status"] = status
        if supporting_related_location_features is not UNSET:
            field_dict["supportingRelatedLocationFeatures"] = supporting_related_location_features
        if supporting_resource is not UNSET:
            field_dict["supportingResource"] = supporting_resource
        if technology_flip_descriptor is not UNSET:
            field_dict["technologyFlipDescriptor"] = technology_flip_descriptor
        if coat_name is not UNSET:
            field_dict["COATName"] = coat_name
        if ee_features is not UNSET:
            field_dict["EEFeatures"] = ee_features
        if tc2calr is not UNSET:
            field_dict["TC2CALR"] = tc2calr
        if tc4calr is not UNSET:
            field_dict["TC4CALR"] = tc4calr

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_planning_ee_features import ResourcePlanningEEFeatures # noqa: PLC0415
        from ..models.resource_planning_location_connection_details import ResourcePlanningLocationConnectionDetails # noqa: PLC0415
        from ..models.resource_planning_nbn_identifiers_item import ResourcePlanningNbnIdentifiersItem # noqa: PLC0415
        from ..models.resource_planning_related_place import ResourcePlanningRelatedPlace # noqa: PLC0415
        from ..models.resource_planning_speed_equipment_upgrade import ResourcePlanningSpeedEquipmentUpgrade # noqa: PLC0415
        from ..models.resource_planning_supporting_related_location_features import ResourcePlanningSupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.resource_planning_supporting_resource import ResourcePlanningSupportingResource # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        change_date = d.pop("changeDate", UNSET)

        changeover_end_date = d.pop("changeoverEndDate", UNSET)

        current_access_technology = d.pop("currentAccessTechnology", UNSET)

        _last_updated = d.pop("lastUpdated", UNSET)
        last_updated: datetime.datetime | Unset
        if isinstance(_last_updated,  Unset):
            last_updated = UNSET
        else:
            last_updated = datetime.datetime.fromisoformat(_last_updated)




        _location_connection_details = d.pop("locationConnectionDetails", UNSET)
        location_connection_details: ResourcePlanningLocationConnectionDetails | Unset
        if isinstance(_location_connection_details,  Unset):
            location_connection_details = UNSET
        else:
            location_connection_details = ResourcePlanningLocationConnectionDetails.from_dict(_location_connection_details)




        _nbn_identifiers = d.pop("nbnIdentifiers", UNSET)
        nbn_identifiers: list[ResourcePlanningNbnIdentifiersItem] | Unset = UNSET
        if _nbn_identifiers is not UNSET:
            nbn_identifiers = []
            for nbn_identifiers_item_data in _nbn_identifiers:
                nbn_identifiers_item = ResourcePlanningNbnIdentifiersItem.from_dict(nbn_identifiers_item_data)



                nbn_identifiers.append(nbn_identifiers_item)


        _related_place = d.pop("relatedPlace", UNSET)
        related_place: ResourcePlanningRelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = ResourcePlanningRelatedPlace.from_dict(_related_place)




        service_class = d.pop("serviceClass", UNSET)

        service_class_description = d.pop("serviceClassDescription", UNSET)

        service_level_region = d.pop("serviceLevelRegion", UNSET)

        service_type = d.pop("serviceType", UNSET)

        _speed_equipment_upgrade = d.pop("speedEquipmentUpgrade", UNSET)
        speed_equipment_upgrade: ResourcePlanningSpeedEquipmentUpgrade | Unset
        if isinstance(_speed_equipment_upgrade,  Unset):
            speed_equipment_upgrade = UNSET
        else:
            speed_equipment_upgrade = ResourcePlanningSpeedEquipmentUpgrade.from_dict(_speed_equipment_upgrade)




        status = d.pop("status", UNSET)

        _supporting_related_location_features = d.pop("supportingRelatedLocationFeatures", UNSET)
        supporting_related_location_features: ResourcePlanningSupportingRelatedLocationFeatures | Unset
        if isinstance(_supporting_related_location_features,  Unset):
            supporting_related_location_features = UNSET
        else:
            supporting_related_location_features = ResourcePlanningSupportingRelatedLocationFeatures.from_dict(_supporting_related_location_features)




        _supporting_resource = d.pop("supportingResource", UNSET)
        supporting_resource: ResourcePlanningSupportingResource | Unset
        if isinstance(_supporting_resource,  Unset):
            supporting_resource = UNSET
        else:
            supporting_resource = ResourcePlanningSupportingResource.from_dict(_supporting_resource)




        technology_flip_descriptor = d.pop("technologyFlipDescriptor", UNSET)

        coat_name = d.pop("COATName", UNSET)

        _ee_features = d.pop("EEFeatures", UNSET)
        ee_features: ResourcePlanningEEFeatures | Unset
        if isinstance(_ee_features,  Unset):
            ee_features = UNSET
        else:
            ee_features = ResourcePlanningEEFeatures.from_dict(_ee_features)




        tc2calr = d.pop("TC2CALR", UNSET)

        tc4calr = d.pop("TC4CALR", UNSET)

        resource_planning = cls(
            id=id,
            change_date=change_date,
            changeover_end_date=changeover_end_date,
            current_access_technology=current_access_technology,
            last_updated=last_updated,
            location_connection_details=location_connection_details,
            nbn_identifiers=nbn_identifiers,
            related_place=related_place,
            service_class=service_class,
            service_class_description=service_class_description,
            service_level_region=service_level_region,
            service_type=service_type,
            speed_equipment_upgrade=speed_equipment_upgrade,
            status=status,
            supporting_related_location_features=supporting_related_location_features,
            supporting_resource=supporting_resource,
            technology_flip_descriptor=technology_flip_descriptor,
            coat_name=coat_name,
            ee_features=ee_features,
            tc2calr=tc2calr,
            tc4calr=tc4calr,
        )


        resource_planning.additional_properties = d
        return resource_planning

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
