from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_qualification_network import check_data_service_qualification_network
from ..models.data_service_qualification_network import DataServiceQualificationNetwork
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_qualification_available_plans_item import DataServiceQualificationAvailablePlansItem
  from ..models.data_service_qualification_enterprise_ethernet_type_0 import DataServiceQualificationEnterpriseEthernetType0
  from ..models.data_service_qualification_resources_item import DataServiceQualificationResourcesItem
  from ..models.data_service_qualification_site_restriction_error_type_0 import DataServiceQualificationSiteRestrictionErrorType0





T = TypeVar("T", bound="DataServiceQualification")



@_attrs_define
class DataServiceQualification:
    """ 
        Attributes:
            id (str): The location ID as queried (LOC… or OPC…). Example: LOC000000000001.
            href (str): URL of this qualification. Example: https://api.checknetworks.tools/v2/data/sq/LOC000000000001.
            network (DataServiceQualificationNetwork): The access network the qualification ran against.
            serviceable (bool): Whether the premises can be served on the network.
            status (str): The carrier's own serviceability status for the premises. Example: Serviceable.
            resources (list[DataServiceQualificationResourcesItem]): The in-ground access resources a service can be
                provisioned on. These are NTD and OTD ports and copper pairs. Empty when the technology needs no resource pick,
                such as a new-install fibre premises.
            available_plans (list[DataServiceQualificationAvailablePlansItem]): The plans you can order at the premises.
                These are the SKUs the order endpoints accept there, so a plan the carrier sells but we can't supply at this
                address is left out. Empty when the lookup is unavailable.

                A key that also holds `billing:read` gets each plan's price: `currency`, `monthly*`, `setup*`, `termMonths` and
                `discount`. They are your prices, from your own price books as we bill them, the same as the plan's row on `GET
                /account/pricing`. A key without `billing:read` gets the plans with none of those fields, as the portal hides
                prices from users without billing access.
            loc_id (None | str | Unset): The premises' NBN Location ID. For NBN queries it equals `id`. For Opticomm queries
                we resolve it from the address. It is null when the premises has no NBN footprint we can resolve.
            service_class (int | None | Unset): The carrier's serviceability class, where reported.
            primary_access_tech (None | str | Unset): The primary access technology, such as FTTP, HFC or FTTC. Example:
                FTTP.
            alternative_tech (None | str | Unset): NBN only. The alternative technology the carrier plans for the premises,
                where reported. An example is Fibre at an upgrade-programme FTTN or FTTC premises.
            uplift_available (bool | Unset): True when the premises is FTTN, FTTB or FTTC with Fibre as the alternative
                technology, and the carrier confirms Fibre Uplift eligibility. The full uplift document is at
                `/nbn/service_qualification/fibre_uplift`.
            additional_install_available (bool | Unset): True when every port or copper pair at the premises is in use and
                the carrier will install another device or pair for a further service. On NBN, order a connect with `ntdId` (or
                `copperPairId`) set to `NEW` and a Standard Install appointment. On Opticomm, order a connect that names no OTD,
                with an Additional Install appointment. The subsequent installation charge applies.
            new_development_charge_applies (bool | None | Unset): NBN only. True when the carrier's New Development Charge
                applies at the premises. Null where the network does not report it.
            region (None | str | Unset): NBN only. The carrier region, where reported.
            poi (None | str | Unset): NBN only. The Point of Interconnect serving the premises.
            site_restriction_error (DataServiceQualificationSiteRestrictionErrorType0 | None | Unset): NBN Service Transfer
                only. The carrier's rejection of the `serviceRef` you supplied, with a code such as RJ002003. Null when the
                transfer validated or you supplied no `serviceRef`.
            enterprise_ethernet (DataServiceQualificationEnterpriseEthernetType0 | None | Unset): The NBN Enterprise
                Ethernet check at the premises. Null when we cannot resolve an NBN footprint or the check was unavailable.
            other_network (DataServiceQualification | None | Unset): The same premises on the other network, where both NBN
                and Opticomm serve it. It is that network's qualification exactly as `/data/sq/{locId}` answers for its own ID,
                without an `otherNetwork` of its own. Null when the premises is on one network only, when that network does not
                answer, or on a transfer check (`serviceRef`), which covers the network you asked about only. Order on whichever
                network is serviceable with the plan you want.
     """

    id: str
    href: str
    network: DataServiceQualificationNetwork
    serviceable: bool
    status: str
    resources: list[DataServiceQualificationResourcesItem]
    available_plans: list[DataServiceQualificationAvailablePlansItem]
    loc_id: None | str | Unset = UNSET
    service_class: int | None | Unset = UNSET
    primary_access_tech: None | str | Unset = UNSET
    alternative_tech: None | str | Unset = UNSET
    uplift_available: bool | Unset = UNSET
    additional_install_available: bool | Unset = UNSET
    new_development_charge_applies: bool | None | Unset = UNSET
    region: None | str | Unset = UNSET
    poi: None | str | Unset = UNSET
    site_restriction_error: DataServiceQualificationSiteRestrictionErrorType0 | None | Unset = UNSET
    enterprise_ethernet: DataServiceQualificationEnterpriseEthernetType0 | None | Unset = UNSET
    other_network: DataServiceQualification | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_qualification_available_plans_item import DataServiceQualificationAvailablePlansItem # noqa: PLC0415
        from ..models.data_service_qualification_enterprise_ethernet_type_0 import DataServiceQualificationEnterpriseEthernetType0 # noqa: PLC0415
        from ..models.data_service_qualification_resources_item import DataServiceQualificationResourcesItem # noqa: PLC0415
        from ..models.data_service_qualification_site_restriction_error_type_0 import DataServiceQualificationSiteRestrictionErrorType0 # noqa: PLC0415
        id = self.id

        href = self.href

        network: str = self.network

        serviceable = self.serviceable

        status = self.status

        resources = []
        for resources_item_data in self.resources:
            resources_item = resources_item_data.to_dict()
            resources.append(resources_item)



        available_plans = []
        for available_plans_item_data in self.available_plans:
            available_plans_item = available_plans_item_data.to_dict()
            available_plans.append(available_plans_item)



        loc_id: None | str | Unset
        if isinstance(self.loc_id, Unset):
            loc_id = UNSET
        else:
            loc_id = self.loc_id

        service_class: int | None | Unset
        if isinstance(self.service_class, Unset):
            service_class = UNSET
        else:
            service_class = self.service_class

        primary_access_tech: None | str | Unset
        if isinstance(self.primary_access_tech, Unset):
            primary_access_tech = UNSET
        else:
            primary_access_tech = self.primary_access_tech

        alternative_tech: None | str | Unset
        if isinstance(self.alternative_tech, Unset):
            alternative_tech = UNSET
        else:
            alternative_tech = self.alternative_tech

        uplift_available = self.uplift_available

        additional_install_available = self.additional_install_available

        new_development_charge_applies: bool | None | Unset
        if isinstance(self.new_development_charge_applies, Unset):
            new_development_charge_applies = UNSET
        else:
            new_development_charge_applies = self.new_development_charge_applies

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        poi: None | str | Unset
        if isinstance(self.poi, Unset):
            poi = UNSET
        else:
            poi = self.poi

        site_restriction_error: dict[str, Any] | None | Unset
        if isinstance(self.site_restriction_error, Unset):
            site_restriction_error = UNSET
        elif isinstance(self.site_restriction_error, DataServiceQualificationSiteRestrictionErrorType0):
            site_restriction_error = self.site_restriction_error.to_dict()
        else:
            site_restriction_error = self.site_restriction_error

        enterprise_ethernet: dict[str, Any] | None | Unset
        if isinstance(self.enterprise_ethernet, Unset):
            enterprise_ethernet = UNSET
        elif isinstance(self.enterprise_ethernet, DataServiceQualificationEnterpriseEthernetType0):
            enterprise_ethernet = self.enterprise_ethernet.to_dict()
        else:
            enterprise_ethernet = self.enterprise_ethernet

        other_network: dict[str, Any] | None | Unset
        if isinstance(self.other_network, Unset):
            other_network = UNSET
        elif isinstance(self.other_network, DataServiceQualification):
            other_network = self.other_network.to_dict()
        else:
            other_network = self.other_network


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "network": network,
            "serviceable": serviceable,
            "status": status,
            "resources": resources,
            "availablePlans": available_plans,
        })
        if loc_id is not UNSET:
            field_dict["locId"] = loc_id
        if service_class is not UNSET:
            field_dict["serviceClass"] = service_class
        if primary_access_tech is not UNSET:
            field_dict["primaryAccessTech"] = primary_access_tech
        if alternative_tech is not UNSET:
            field_dict["alternativeTech"] = alternative_tech
        if uplift_available is not UNSET:
            field_dict["upliftAvailable"] = uplift_available
        if additional_install_available is not UNSET:
            field_dict["additionalInstallAvailable"] = additional_install_available
        if new_development_charge_applies is not UNSET:
            field_dict["newDevelopmentChargeApplies"] = new_development_charge_applies
        if region is not UNSET:
            field_dict["region"] = region
        if poi is not UNSET:
            field_dict["poi"] = poi
        if site_restriction_error is not UNSET:
            field_dict["siteRestrictionError"] = site_restriction_error
        if enterprise_ethernet is not UNSET:
            field_dict["enterpriseEthernet"] = enterprise_ethernet
        if other_network is not UNSET:
            field_dict["otherNetwork"] = other_network

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_qualification_available_plans_item import DataServiceQualificationAvailablePlansItem # noqa: PLC0415
        from ..models.data_service_qualification_enterprise_ethernet_type_0 import DataServiceQualificationEnterpriseEthernetType0 # noqa: PLC0415
        from ..models.data_service_qualification_resources_item import DataServiceQualificationResourcesItem # noqa: PLC0415
        from ..models.data_service_qualification_site_restriction_error_type_0 import DataServiceQualificationSiteRestrictionErrorType0 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        network = check_data_service_qualification_network(d.pop("network"))




        serviceable = d.pop("serviceable")

        status = d.pop("status")

        resources = []
        _resources = d.pop("resources")
        for resources_item_data in (_resources):
            resources_item = DataServiceQualificationResourcesItem.from_dict(resources_item_data)



            resources.append(resources_item)


        available_plans = []
        _available_plans = d.pop("availablePlans")
        for available_plans_item_data in (_available_plans):
            available_plans_item = DataServiceQualificationAvailablePlansItem.from_dict(available_plans_item_data)



            available_plans.append(available_plans_item)


        def _parse_loc_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        loc_id = _parse_loc_id(d.pop("locId", UNSET))


        def _parse_service_class(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_class = _parse_service_class(d.pop("serviceClass", UNSET))


        def _parse_primary_access_tech(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_access_tech = _parse_primary_access_tech(d.pop("primaryAccessTech", UNSET))


        def _parse_alternative_tech(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternative_tech = _parse_alternative_tech(d.pop("alternativeTech", UNSET))


        uplift_available = d.pop("upliftAvailable", UNSET)

        additional_install_available = d.pop("additionalInstallAvailable", UNSET)

        def _parse_new_development_charge_applies(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        new_development_charge_applies = _parse_new_development_charge_applies(d.pop("newDevelopmentChargeApplies", UNSET))


        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))


        def _parse_poi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi = _parse_poi(d.pop("poi", UNSET))


        def _parse_site_restriction_error(data: object) -> DataServiceQualificationSiteRestrictionErrorType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                site_restriction_error_type_0 = DataServiceQualificationSiteRestrictionErrorType0.from_dict(data)



                return site_restriction_error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceQualificationSiteRestrictionErrorType0 | None | Unset, data)

        site_restriction_error = _parse_site_restriction_error(d.pop("siteRestrictionError", UNSET))


        def _parse_enterprise_ethernet(data: object) -> DataServiceQualificationEnterpriseEthernetType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                enterprise_ethernet_type_0 = DataServiceQualificationEnterpriseEthernetType0.from_dict(data)



                return enterprise_ethernet_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceQualificationEnterpriseEthernetType0 | None | Unset, data)

        enterprise_ethernet = _parse_enterprise_ethernet(d.pop("enterpriseEthernet", UNSET))


        def _parse_other_network(data: object) -> DataServiceQualification | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                other_network_type_0 = DataServiceQualification.from_dict(data)



                return other_network_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceQualification | None | Unset, data)

        other_network = _parse_other_network(d.pop("otherNetwork", UNSET))


        data_service_qualification = cls(
            id=id,
            href=href,
            network=network,
            serviceable=serviceable,
            status=status,
            resources=resources,
            available_plans=available_plans,
            loc_id=loc_id,
            service_class=service_class,
            primary_access_tech=primary_access_tech,
            alternative_tech=alternative_tech,
            uplift_available=uplift_available,
            additional_install_available=additional_install_available,
            new_development_charge_applies=new_development_charge_applies,
            region=region,
            poi=poi,
            site_restriction_error=site_restriction_error,
            enterprise_ethernet=enterprise_ethernet,
            other_network=other_network,
        )


        data_service_qualification.additional_properties = d
        return data_service_qualification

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
