from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.bandwidth_rates import BandwidthRates
  from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure
  from ..models.nbn_speed_tier_support import NbnSpeedTierSupport
  from ..models.nbn_uni_port import NbnUniPort





T = TypeVar("T", bound="SupportingResource")



@_attrs_define
class SupportingResource:
    """ A network resource at the location. It is an NTD (FTTP, HFC, Fixed Wireless) or a copper line (`CopperLineResource`,
    FTTN/FTTB/FTTC).

        Attributes:
            type_ (str | Unset):  Example: NTD.
            id (str | Unset):  Example: NTD000000000001.
            version (str | Unset):
            service_id_match (bool | Unset): On a copper line, whether it carries the `serviceRef` the request named.
                Returned only when the request carried `serviceRef`.
            network_coexistence (bool | Unset):
            serviceability_class (str | Unset):
            remediation_required (bool | Unset):
            subsequent_installation_charge_applies (bool | Unset):
            copper_pair_status (str | Unset):
            last_active_date (str | Unset):
            nbn_service_status (str | Unset):  Example: Line In Use.
            bandwidth_rates_supported (list[BandwidthRates] | Unset):
            copper_bandwidth_rates (list[NbnBandwidthMeasure] | Unset):
            uni_port_d (list[NbnUniPort] | Unset): The NTD's data ports.
            ntd_location (str | Unset):  Example: INDOOR.
            ntd_type (str | Unset):  Example: INTERNAL.
            ntd_power_type (str | Unset):  Example: AC.
            ntd_version (str | Unset):  Example: V1.
            ntdmac_address (str | Unset):
            ntd_bandwidth (list[NbnBandwidthMeasure] | Unset):
            speed_tiers_supported (list[NbnSpeedTierSupport] | Unset): Whether the installed NTD supports each high speed
                tier.
     """

    type_: str | Unset = UNSET
    id: str | Unset = UNSET
    version: str | Unset = UNSET
    service_id_match: bool | Unset = UNSET
    network_coexistence: bool | Unset = UNSET
    serviceability_class: str | Unset = UNSET
    remediation_required: bool | Unset = UNSET
    subsequent_installation_charge_applies: bool | Unset = UNSET
    copper_pair_status: str | Unset = UNSET
    last_active_date: str | Unset = UNSET
    nbn_service_status: str | Unset = UNSET
    bandwidth_rates_supported: list[BandwidthRates] | Unset = UNSET
    copper_bandwidth_rates: list[NbnBandwidthMeasure] | Unset = UNSET
    uni_port_d: list[NbnUniPort] | Unset = UNSET
    ntd_location: str | Unset = UNSET
    ntd_type: str | Unset = UNSET
    ntd_power_type: str | Unset = UNSET
    ntd_version: str | Unset = UNSET
    ntdmac_address: str | Unset = UNSET
    ntd_bandwidth: list[NbnBandwidthMeasure] | Unset = UNSET
    speed_tiers_supported: list[NbnSpeedTierSupport] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bandwidth_rates import BandwidthRates # noqa: PLC0415
        from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure # noqa: PLC0415
        from ..models.nbn_speed_tier_support import NbnSpeedTierSupport # noqa: PLC0415
        from ..models.nbn_uni_port import NbnUniPort # noqa: PLC0415
        type_ = self.type_

        id = self.id

        version = self.version

        service_id_match = self.service_id_match

        network_coexistence = self.network_coexistence

        serviceability_class = self.serviceability_class

        remediation_required = self.remediation_required

        subsequent_installation_charge_applies = self.subsequent_installation_charge_applies

        copper_pair_status = self.copper_pair_status

        last_active_date = self.last_active_date

        nbn_service_status = self.nbn_service_status

        bandwidth_rates_supported: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bandwidth_rates_supported, Unset):
            bandwidth_rates_supported = []
            for bandwidth_rates_supported_item_data in self.bandwidth_rates_supported:
                bandwidth_rates_supported_item = bandwidth_rates_supported_item_data.to_dict()
                bandwidth_rates_supported.append(bandwidth_rates_supported_item)



        copper_bandwidth_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.copper_bandwidth_rates, Unset):
            copper_bandwidth_rates = []
            for copper_bandwidth_rates_item_data in self.copper_bandwidth_rates:
                copper_bandwidth_rates_item = copper_bandwidth_rates_item_data.to_dict()
                copper_bandwidth_rates.append(copper_bandwidth_rates_item)



        uni_port_d: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.uni_port_d, Unset):
            uni_port_d = []
            for uni_port_d_item_data in self.uni_port_d:
                uni_port_d_item = uni_port_d_item_data.to_dict()
                uni_port_d.append(uni_port_d_item)



        ntd_location = self.ntd_location

        ntd_type = self.ntd_type

        ntd_power_type = self.ntd_power_type

        ntd_version = self.ntd_version

        ntdmac_address = self.ntdmac_address

        ntd_bandwidth: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ntd_bandwidth, Unset):
            ntd_bandwidth = []
            for ntd_bandwidth_item_data in self.ntd_bandwidth:
                ntd_bandwidth_item = ntd_bandwidth_item_data.to_dict()
                ntd_bandwidth.append(ntd_bandwidth_item)



        speed_tiers_supported: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.speed_tiers_supported, Unset):
            speed_tiers_supported = []
            for speed_tiers_supported_item_data in self.speed_tiers_supported:
                speed_tiers_supported_item = speed_tiers_supported_item_data.to_dict()
                speed_tiers_supported.append(speed_tiers_supported_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if version is not UNSET:
            field_dict["version"] = version
        if service_id_match is not UNSET:
            field_dict["serviceIDMatch"] = service_id_match
        if network_coexistence is not UNSET:
            field_dict["networkCoexistence"] = network_coexistence
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if remediation_required is not UNSET:
            field_dict["remediationRequired"] = remediation_required
        if subsequent_installation_charge_applies is not UNSET:
            field_dict["subsequentInstallationChargeApplies"] = subsequent_installation_charge_applies
        if copper_pair_status is not UNSET:
            field_dict["copperPairStatus"] = copper_pair_status
        if last_active_date is not UNSET:
            field_dict["lastActiveDate"] = last_active_date
        if nbn_service_status is not UNSET:
            field_dict["NBNServiceStatus"] = nbn_service_status
        if bandwidth_rates_supported is not UNSET:
            field_dict["bandwidthRatesSupported"] = bandwidth_rates_supported
        if copper_bandwidth_rates is not UNSET:
            field_dict["copperBandwidthRates"] = copper_bandwidth_rates
        if uni_port_d is not UNSET:
            field_dict["uniPortD"] = uni_port_d
        if ntd_location is not UNSET:
            field_dict["NTDLocation"] = ntd_location
        if ntd_type is not UNSET:
            field_dict["NTDType"] = ntd_type
        if ntd_power_type is not UNSET:
            field_dict["NTDPowerType"] = ntd_power_type
        if ntd_version is not UNSET:
            field_dict["NTDVersion"] = ntd_version
        if ntdmac_address is not UNSET:
            field_dict["NTDMACAddress"] = ntdmac_address
        if ntd_bandwidth is not UNSET:
            field_dict["NTDBandwidth"] = ntd_bandwidth
        if speed_tiers_supported is not UNSET:
            field_dict["speedTiersSupported"] = speed_tiers_supported

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bandwidth_rates import BandwidthRates # noqa: PLC0415
        from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure # noqa: PLC0415
        from ..models.nbn_speed_tier_support import NbnSpeedTierSupport # noqa: PLC0415
        from ..models.nbn_uni_port import NbnUniPort # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        id = d.pop("id", UNSET)

        version = d.pop("version", UNSET)

        service_id_match = d.pop("serviceIDMatch", UNSET)

        network_coexistence = d.pop("networkCoexistence", UNSET)

        serviceability_class = d.pop("serviceabilityClass", UNSET)

        remediation_required = d.pop("remediationRequired", UNSET)

        subsequent_installation_charge_applies = d.pop("subsequentInstallationChargeApplies", UNSET)

        copper_pair_status = d.pop("copperPairStatus", UNSET)

        last_active_date = d.pop("lastActiveDate", UNSET)

        nbn_service_status = d.pop("NBNServiceStatus", UNSET)

        _bandwidth_rates_supported = d.pop("bandwidthRatesSupported", UNSET)
        bandwidth_rates_supported: list[BandwidthRates] | Unset = UNSET
        if _bandwidth_rates_supported is not UNSET:
            bandwidth_rates_supported = []
            for bandwidth_rates_supported_item_data in _bandwidth_rates_supported:
                bandwidth_rates_supported_item = BandwidthRates.from_dict(bandwidth_rates_supported_item_data)



                bandwidth_rates_supported.append(bandwidth_rates_supported_item)


        _copper_bandwidth_rates = d.pop("copperBandwidthRates", UNSET)
        copper_bandwidth_rates: list[NbnBandwidthMeasure] | Unset = UNSET
        if _copper_bandwidth_rates is not UNSET:
            copper_bandwidth_rates = []
            for copper_bandwidth_rates_item_data in _copper_bandwidth_rates:
                copper_bandwidth_rates_item = NbnBandwidthMeasure.from_dict(copper_bandwidth_rates_item_data)



                copper_bandwidth_rates.append(copper_bandwidth_rates_item)


        _uni_port_d = d.pop("uniPortD", UNSET)
        uni_port_d: list[NbnUniPort] | Unset = UNSET
        if _uni_port_d is not UNSET:
            uni_port_d = []
            for uni_port_d_item_data in _uni_port_d:
                uni_port_d_item = NbnUniPort.from_dict(uni_port_d_item_data)



                uni_port_d.append(uni_port_d_item)


        ntd_location = d.pop("NTDLocation", UNSET)

        ntd_type = d.pop("NTDType", UNSET)

        ntd_power_type = d.pop("NTDPowerType", UNSET)

        ntd_version = d.pop("NTDVersion", UNSET)

        ntdmac_address = d.pop("NTDMACAddress", UNSET)

        _ntd_bandwidth = d.pop("NTDBandwidth", UNSET)
        ntd_bandwidth: list[NbnBandwidthMeasure] | Unset = UNSET
        if _ntd_bandwidth is not UNSET:
            ntd_bandwidth = []
            for ntd_bandwidth_item_data in _ntd_bandwidth:
                ntd_bandwidth_item = NbnBandwidthMeasure.from_dict(ntd_bandwidth_item_data)



                ntd_bandwidth.append(ntd_bandwidth_item)


        _speed_tiers_supported = d.pop("speedTiersSupported", UNSET)
        speed_tiers_supported: list[NbnSpeedTierSupport] | Unset = UNSET
        if _speed_tiers_supported is not UNSET:
            speed_tiers_supported = []
            for speed_tiers_supported_item_data in _speed_tiers_supported:
                speed_tiers_supported_item = NbnSpeedTierSupport.from_dict(speed_tiers_supported_item_data)



                speed_tiers_supported.append(speed_tiers_supported_item)


        supporting_resource = cls(
            type_=type_,
            id=id,
            version=version,
            service_id_match=service_id_match,
            network_coexistence=network_coexistence,
            serviceability_class=serviceability_class,
            remediation_required=remediation_required,
            subsequent_installation_charge_applies=subsequent_installation_charge_applies,
            copper_pair_status=copper_pair_status,
            last_active_date=last_active_date,
            nbn_service_status=nbn_service_status,
            bandwidth_rates_supported=bandwidth_rates_supported,
            copper_bandwidth_rates=copper_bandwidth_rates,
            uni_port_d=uni_port_d,
            ntd_location=ntd_location,
            ntd_type=ntd_type,
            ntd_power_type=ntd_power_type,
            ntd_version=ntd_version,
            ntdmac_address=ntdmac_address,
            ntd_bandwidth=ntd_bandwidth,
            speed_tiers_supported=speed_tiers_supported,
        )


        supporting_resource.additional_properties = d
        return supporting_resource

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
