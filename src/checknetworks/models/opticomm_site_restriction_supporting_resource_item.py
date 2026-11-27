from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item import OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem
  from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_d_item import OpticommSiteRestrictionSupportingResourceItemOuiPortDItem
  from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_v_item import OpticommSiteRestrictionSupportingResourceItemOuiPortVItem





T = TypeVar("T", bound="OpticommSiteRestrictionSupportingResourceItem")



@_attrs_define
class OpticommSiteRestrictionSupportingResourceItem:
    """ 
        Attributes:
            id (str | Unset):  Example: OTD000000027035.
            type_ (str | Unset):  Example: OTD.
            version (str | Unset):
            otd_bandwidth (list[OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem] | Unset):
            otd_install_date (str | Unset):
            serial (str | Unset):
            vendor (str | Unset):
            model (str | Unset):
            oui_port_d (list[OpticommSiteRestrictionSupportingResourceItemOuiPortDItem] | Unset):
            oui_port_v (list[OpticommSiteRestrictionSupportingResourceItemOuiPortVItem] | Unset):
            battery_power_unit (bool | Unset):
            battery_power_unit_monitored (str | Unset):
            power_supplywith_battery_backup_install_date (str | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
     """

    id: str | Unset = UNSET
    type_: str | Unset = UNSET
    version: str | Unset = UNSET
    otd_bandwidth: list[OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem] | Unset = UNSET
    otd_install_date: str | Unset = UNSET
    serial: str | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    oui_port_d: list[OpticommSiteRestrictionSupportingResourceItemOuiPortDItem] | Unset = UNSET
    oui_port_v: list[OpticommSiteRestrictionSupportingResourceItemOuiPortVItem] | Unset = UNSET
    battery_power_unit: bool | Unset = UNSET
    battery_power_unit_monitored: str | Unset = UNSET
    power_supplywith_battery_backup_install_date: str | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item import OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_d_item import OpticommSiteRestrictionSupportingResourceItemOuiPortDItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_v_item import OpticommSiteRestrictionSupportingResourceItemOuiPortVItem # noqa: PLC0415
        id = self.id

        type_ = self.type_

        version = self.version

        otd_bandwidth: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.otd_bandwidth, Unset):
            otd_bandwidth = []
            for otd_bandwidth_item_data in self.otd_bandwidth:
                otd_bandwidth_item = otd_bandwidth_item_data.to_dict()
                otd_bandwidth.append(otd_bandwidth_item)



        otd_install_date = self.otd_install_date

        serial = self.serial

        vendor = self.vendor

        model = self.model

        oui_port_d: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.oui_port_d, Unset):
            oui_port_d = []
            for oui_port_d_item_data in self.oui_port_d:
                oui_port_d_item = oui_port_d_item_data.to_dict()
                oui_port_d.append(oui_port_d_item)



        oui_port_v: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.oui_port_v, Unset):
            oui_port_v = []
            for oui_port_v_item_data in self.oui_port_v:
                oui_port_v_item = oui_port_v_item_data.to_dict()
                oui_port_v.append(oui_port_v_item)



        battery_power_unit = self.battery_power_unit

        battery_power_unit_monitored = self.battery_power_unit_monitored

        power_supplywith_battery_backup_install_date = self.power_supplywith_battery_backup_install_date

        base_type = self.base_type

        schema_location = self.schema_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version
        if otd_bandwidth is not UNSET:
            field_dict["OTDBandwidth"] = otd_bandwidth
        if otd_install_date is not UNSET:
            field_dict["OTDInstallDate"] = otd_install_date
        if serial is not UNSET:
            field_dict["serial"] = serial
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if oui_port_d is not UNSET:
            field_dict["ouiPortD"] = oui_port_d
        if oui_port_v is not UNSET:
            field_dict["ouiPortV"] = oui_port_v
        if battery_power_unit is not UNSET:
            field_dict["batteryPowerUnit"] = battery_power_unit
        if battery_power_unit_monitored is not UNSET:
            field_dict["batteryPowerUnitMonitored"] = battery_power_unit_monitored
        if power_supplywith_battery_backup_install_date is not UNSET:
            field_dict["powerSupplywithBatteryBackupInstallDate"] = power_supplywith_battery_backup_install_date
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item import OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_d_item import OpticommSiteRestrictionSupportingResourceItemOuiPortDItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item_oui_port_v_item import OpticommSiteRestrictionSupportingResourceItemOuiPortVItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        _otd_bandwidth = d.pop("OTDBandwidth", UNSET)
        otd_bandwidth: list[OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem] | Unset = UNSET
        if _otd_bandwidth is not UNSET:
            otd_bandwidth = []
            for otd_bandwidth_item_data in _otd_bandwidth:
                otd_bandwidth_item = OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem.from_dict(otd_bandwidth_item_data)



                otd_bandwidth.append(otd_bandwidth_item)


        otd_install_date = d.pop("OTDInstallDate", UNSET)

        serial = d.pop("serial", UNSET)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        _oui_port_d = d.pop("ouiPortD", UNSET)
        oui_port_d: list[OpticommSiteRestrictionSupportingResourceItemOuiPortDItem] | Unset = UNSET
        if _oui_port_d is not UNSET:
            oui_port_d = []
            for oui_port_d_item_data in _oui_port_d:
                oui_port_d_item = OpticommSiteRestrictionSupportingResourceItemOuiPortDItem.from_dict(oui_port_d_item_data)



                oui_port_d.append(oui_port_d_item)


        _oui_port_v = d.pop("ouiPortV", UNSET)
        oui_port_v: list[OpticommSiteRestrictionSupportingResourceItemOuiPortVItem] | Unset = UNSET
        if _oui_port_v is not UNSET:
            oui_port_v = []
            for oui_port_v_item_data in _oui_port_v:
                oui_port_v_item = OpticommSiteRestrictionSupportingResourceItemOuiPortVItem.from_dict(oui_port_v_item_data)



                oui_port_v.append(oui_port_v_item)


        battery_power_unit = d.pop("batteryPowerUnit", UNSET)

        battery_power_unit_monitored = d.pop("batteryPowerUnitMonitored", UNSET)

        power_supplywith_battery_backup_install_date = d.pop("powerSupplywithBatteryBackupInstallDate", UNSET)

        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        opticomm_site_restriction_supporting_resource_item = cls(
            id=id,
            type_=type_,
            version=version,
            otd_bandwidth=otd_bandwidth,
            otd_install_date=otd_install_date,
            serial=serial,
            vendor=vendor,
            model=model,
            oui_port_d=oui_port_d,
            oui_port_v=oui_port_v,
            battery_power_unit=battery_power_unit,
            battery_power_unit_monitored=battery_power_unit_monitored,
            power_supplywith_battery_backup_install_date=power_supplywith_battery_backup_install_date,
            base_type=base_type,
            schema_location=schema_location,
        )


        opticomm_site_restriction_supporting_resource_item.additional_properties = d
        return opticomm_site_restriction_supporting_resource_item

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
