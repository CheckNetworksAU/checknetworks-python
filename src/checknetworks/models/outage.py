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
  from ..models.impacted_features import ImpactedFeatures
  from ..models.impacted_services import ImpactedServices
  from ..models.interruptions import Interruptions
  from ..models.outage_details import OutageDetails





T = TypeVar("T", bound="Outage")



@_attrs_define
class Outage:
    """ 
        Attributes:
            id (str | Unset): The Outage Reference Number
            status (str | Unset): The status of the Outage
            query_date_time (datetime.datetime | Unset): When this query was received
            outage (OutageDetails | Unset):
            impacted_features (list[ImpactedFeatures] | Unset):
            impacted_services (list[ImpactedServices] | Unset):
            interruptions (list[Interruptions] | Unset):
     """

    id: str | Unset = UNSET
    status: str | Unset = UNSET
    query_date_time: datetime.datetime | Unset = UNSET
    outage: OutageDetails | Unset = UNSET
    impacted_features: list[ImpactedFeatures] | Unset = UNSET
    impacted_services: list[ImpactedServices] | Unset = UNSET
    interruptions: list[Interruptions] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.impacted_features import ImpactedFeatures # noqa: PLC0415
        from ..models.impacted_services import ImpactedServices # noqa: PLC0415
        from ..models.interruptions import Interruptions # noqa: PLC0415
        from ..models.outage_details import OutageDetails # noqa: PLC0415
        id = self.id

        status = self.status

        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        outage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.outage, Unset):
            outage = self.outage.to_dict()

        impacted_features: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.impacted_features, Unset):
            impacted_features = []
            for impacted_features_item_data in self.impacted_features:
                impacted_features_item = impacted_features_item_data.to_dict()
                impacted_features.append(impacted_features_item)



        impacted_services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.impacted_services, Unset):
            impacted_services = []
            for impacted_services_item_data in self.impacted_services:
                impacted_services_item = impacted_services_item_data.to_dict()
                impacted_services.append(impacted_services_item)



        interruptions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interruptions, Unset):
            interruptions = []
            for interruptions_item_data in self.interruptions:
                interruptions_item = interruptions_item_data.to_dict()
                interruptions.append(interruptions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if outage is not UNSET:
            field_dict["outage"] = outage
        if impacted_features is not UNSET:
            field_dict["impactedFeatures"] = impacted_features
        if impacted_services is not UNSET:
            field_dict["impactedServices"] = impacted_services
        if interruptions is not UNSET:
            field_dict["interruptions"] = interruptions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.impacted_features import ImpactedFeatures # noqa: PLC0415
        from ..models.impacted_services import ImpactedServices # noqa: PLC0415
        from ..models.interruptions import Interruptions # noqa: PLC0415
        from ..models.outage_details import OutageDetails # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        status = d.pop("status", UNSET)

        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        _outage = d.pop("outage", UNSET)
        outage: OutageDetails | Unset
        if isinstance(_outage,  Unset):
            outage = UNSET
        else:
            outage = OutageDetails.from_dict(_outage)




        _impacted_features = d.pop("impactedFeatures", UNSET)
        impacted_features: list[ImpactedFeatures] | Unset = UNSET
        if _impacted_features is not UNSET:
            impacted_features = []
            for impacted_features_item_data in _impacted_features:
                impacted_features_item = ImpactedFeatures.from_dict(impacted_features_item_data)



                impacted_features.append(impacted_features_item)


        _impacted_services = d.pop("impactedServices", UNSET)
        impacted_services: list[ImpactedServices] | Unset = UNSET
        if _impacted_services is not UNSET:
            impacted_services = []
            for impacted_services_item_data in _impacted_services:
                impacted_services_item = ImpactedServices.from_dict(impacted_services_item_data)



                impacted_services.append(impacted_services_item)


        _interruptions = d.pop("interruptions", UNSET)
        interruptions: list[Interruptions] | Unset = UNSET
        if _interruptions is not UNSET:
            interruptions = []
            for interruptions_item_data in _interruptions:
                interruptions_item = Interruptions.from_dict(interruptions_item_data)



                interruptions.append(interruptions_item)


        outage = cls(
            id=id,
            status=status,
            query_date_time=query_date_time,
            outage=outage,
            impacted_features=impacted_features,
            impacted_services=impacted_services,
            interruptions=interruptions,
        )


        outage.additional_properties = d
        return outage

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
