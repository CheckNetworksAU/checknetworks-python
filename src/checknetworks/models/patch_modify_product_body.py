from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_modify_product_body_installation_workforce import check_patch_modify_product_body_installation_workforce
from ..models.patch_modify_product_body_installation_workforce import PatchModifyProductBodyInstallationWorkforce
from ..models.patch_modify_product_body_ntd_type import check_patch_modify_product_body_ntd_type
from ..models.patch_modify_product_body_ntd_type import PatchModifyProductBodyNtdType
from ..models.patch_modify_product_body_port_id import check_patch_modify_product_body_port_id
from ..models.patch_modify_product_body_port_id import PatchModifyProductBodyPortId
from ..models.patch_modify_product_body_speed_and_duplex import check_patch_modify_product_body_speed_and_duplex
from ..models.patch_modify_product_body_speed_and_duplex import PatchModifyProductBodySpeedAndDuplex
from ..models.patch_modify_product_body_stability_profile import check_patch_modify_product_body_stability_profile
from ..models.patch_modify_product_body_stability_profile import PatchModifyProductBodyStabilityProfile
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PatchModifyProductBody")



@_attrs_define
class PatchModifyProductBody:
    """ 
        Attributes:
            product_sku (str): The SKU of the Bandwidth Product to change to, from
                GET /data/services/{ref}/speed-change.
                For Example: "NBN-BW-TC4-L2-100_40-FTP"
            service_restoration_sla (str | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.
                (Optional) The SKU of the Service Restoration SLA to change to. We ignore it if empty.
                A Premium or Enhanced SLA costs extra.
                You cannot set an Enhanced SLA for a (NWAS) Fixed Wireless service, or for a residential-grade bandwidth.
                For Example: "NBN-SLA-TC4-STD"
            stability_profile (PatchModifyProductBodyStabilityProfile | Unset): **🚧 Coming Soon — not yet available.** A
                value is `422`.
                (Optional, NCAS (FTTN/FTTB) only) The stability profile to use. We ignore it if empty.
                For Example: "Stable"
            vlan_id (int | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.

                (Optional) Changes the VLAN ID the CPE must supply to the UNI
                Port. It applies to Tagged services only. We ignore it if
                empty.
                For Example: "100"
            wiring_isolation (bool | Unset): **🚧 Coming Soon — not yet available.** `true` is `422`.
                (Optional, NCAS (FTTC) only) Requests Wiring Isolation.
                You cannot modify any other attribute in this order. You must send a Standard Install `appointmentRef`. Default:
                False.
            appointment_ref (str | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.
                (Optional) The nbn Appointment Ref # of an appointment this modification needs.
                You must send it for the following:
                 -  FTTC where `wiringIsolation` is true
                 -  FTTP for Hyperfast NTD replacement via NBN Co Install
                 -  HFC for Hyperfast NTD replacement via NBN Co Install
                 -  FW for FW HST NTD replacement via NBN Co Install
            end_user_ref (str | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.

                (Optional, NFAS/NCAS only) Changes the End User for this service.
                For example, "EUP000000000001"
            customer_required_date (datetime.date | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.

                (Optional) Changes the Customer Required Date for this order.
                Date format: "YYYY-MM-DD"
                It applies to NTD replacement orders with delivery details only.
            remove_battery_backup (bool | Unset): **🚧 Coming Soon — not yet available.** `true` is `422`.
                (Optional, NFAS only) Send "true" to disable the Battery Backup for this Product Instance. We ignore "false".
                You need Informed Consent from the End User first.
                 Default: False.
            installation_workforce (PatchModifyProductBodyInstallationWorkforce | Unset): **🚧 Coming Soon — not yet
                available.** A value is `422`.
                (Conditional, NHAS only) The Installation Workforce for the network shortfall and missing devices.
                Do not send it for HFC SC24 orders against an existing NTD.
                If a device needs installing, we prefer "NBN Co Install".
            ntd_mac_address (str | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.
                (Conditional, NHAS only) The MAC Address of the existing NTD.
                Send it if `installationWorkforce` is "RSP Install" or "RSP Install End User". Do not send it if
                `installationWorkforce` is "NBN Co Install" or "NBN Co Install End User".
            ntd_serial_number (str | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.
                (Conditional, NHAS only) The Serial Number of the existing NTD.
                Send it if `installationWorkforce` is "RSP Install" or "RSP Install End User". Do not send it if
                `installationWorkforce` is "NBN Co Install" or "NBN Co Install End User".
            ntd_type (PatchModifyProductBodyNtdType | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.
                (Optional, NFAS Residential Hyperfast Uplift only) The type of new Hyperfast NTD to upgrade to.
                 - "1_PORT" - default option
                 - "4_PORT" - additional upgrade fee may apply
            port_id (PatchModifyProductBodyPortId | Unset): **🚧 Coming Soon — not yet available.** A value is `422`.

                (Optional, NFAS only) Moves the service to a different UNI
                Port on the NTD. It does not apply to a V3 (1_PORT) NTD.
                The new Port cannot be zero (0), "Used" or reserved.
            speed_and_duplex (PatchModifyProductBodySpeedAndDuplex | Unset): **🚧 Coming Soon — not yet available.** A value
                is `422`.
                (Optional, older NFAS only) It does not apply to services with V13, V14 or newer Product Templates.
            after_hours (bool | Unset): **🚧 Coming Soon — not yet available.** `true` is `422`.
                For EEAS (Enterprise Ethernet) products only. Asks for this Modify Order to be processed after standard business
                hours.
                 Default: False.
     """

    product_sku: str
    service_restoration_sla: str | Unset = UNSET
    stability_profile: PatchModifyProductBodyStabilityProfile | Unset = UNSET
    vlan_id: int | Unset = UNSET
    wiring_isolation: bool | Unset = False
    appointment_ref: str | Unset = UNSET
    end_user_ref: str | Unset = UNSET
    customer_required_date: datetime.date | Unset = UNSET
    remove_battery_backup: bool | Unset = False
    installation_workforce: PatchModifyProductBodyInstallationWorkforce | Unset = UNSET
    ntd_mac_address: str | Unset = UNSET
    ntd_serial_number: str | Unset = UNSET
    ntd_type: PatchModifyProductBodyNtdType | Unset = UNSET
    port_id: PatchModifyProductBodyPortId | Unset = UNSET
    speed_and_duplex: PatchModifyProductBodySpeedAndDuplex | Unset = UNSET
    after_hours: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_sku = self.product_sku

        service_restoration_sla = self.service_restoration_sla

        stability_profile: str | Unset = UNSET
        if not isinstance(self.stability_profile, Unset):
            stability_profile = self.stability_profile


        vlan_id = self.vlan_id

        wiring_isolation = self.wiring_isolation

        appointment_ref = self.appointment_ref

        end_user_ref = self.end_user_ref

        customer_required_date: str | Unset = UNSET
        if not isinstance(self.customer_required_date, Unset):
            customer_required_date = self.customer_required_date.isoformat()

        remove_battery_backup = self.remove_battery_backup

        installation_workforce: str | Unset = UNSET
        if not isinstance(self.installation_workforce, Unset):
            installation_workforce = self.installation_workforce


        ntd_mac_address = self.ntd_mac_address

        ntd_serial_number = self.ntd_serial_number

        ntd_type: str | Unset = UNSET
        if not isinstance(self.ntd_type, Unset):
            ntd_type = self.ntd_type


        port_id: int | Unset = UNSET
        if not isinstance(self.port_id, Unset):
            port_id = self.port_id


        speed_and_duplex: str | Unset = UNSET
        if not isinstance(self.speed_and_duplex, Unset):
            speed_and_duplex = self.speed_and_duplex


        after_hours = self.after_hours


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "productSku": product_sku,
        })
        if service_restoration_sla is not UNSET:
            field_dict["serviceRestorationSla"] = service_restoration_sla
        if stability_profile is not UNSET:
            field_dict["stabilityProfile"] = stability_profile
        if vlan_id is not UNSET:
            field_dict["vlanId"] = vlan_id
        if wiring_isolation is not UNSET:
            field_dict["wiringIsolation"] = wiring_isolation
        if appointment_ref is not UNSET:
            field_dict["appointmentRef"] = appointment_ref
        if end_user_ref is not UNSET:
            field_dict["endUserRef"] = end_user_ref
        if customer_required_date is not UNSET:
            field_dict["customerRequiredDate"] = customer_required_date
        if remove_battery_backup is not UNSET:
            field_dict["removeBatteryBackup"] = remove_battery_backup
        if installation_workforce is not UNSET:
            field_dict["installationWorkforce"] = installation_workforce
        if ntd_mac_address is not UNSET:
            field_dict["ntdMacAddress"] = ntd_mac_address
        if ntd_serial_number is not UNSET:
            field_dict["ntdSerialNumber"] = ntd_serial_number
        if ntd_type is not UNSET:
            field_dict["ntdType"] = ntd_type
        if port_id is not UNSET:
            field_dict["portId"] = port_id
        if speed_and_duplex is not UNSET:
            field_dict["speedAndDuplex"] = speed_and_duplex
        if after_hours is not UNSET:
            field_dict["afterHours"] = after_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_sku = d.pop("productSku")

        service_restoration_sla = d.pop("serviceRestorationSla", UNSET)

        _stability_profile = d.pop("stabilityProfile", UNSET)
        stability_profile: PatchModifyProductBodyStabilityProfile | Unset
        if isinstance(_stability_profile,  Unset):
            stability_profile = UNSET
        else:
            stability_profile = check_patch_modify_product_body_stability_profile(_stability_profile)




        vlan_id = d.pop("vlanId", UNSET)

        wiring_isolation = d.pop("wiringIsolation", UNSET)

        appointment_ref = d.pop("appointmentRef", UNSET)

        end_user_ref = d.pop("endUserRef", UNSET)

        _customer_required_date = d.pop("customerRequiredDate", UNSET)
        customer_required_date: datetime.date | Unset
        if isinstance(_customer_required_date,  Unset):
            customer_required_date = UNSET
        else:
            customer_required_date = datetime.date.fromisoformat(_customer_required_date)




        remove_battery_backup = d.pop("removeBatteryBackup", UNSET)

        _installation_workforce = d.pop("installationWorkforce", UNSET)
        installation_workforce: PatchModifyProductBodyInstallationWorkforce | Unset
        if isinstance(_installation_workforce,  Unset):
            installation_workforce = UNSET
        else:
            installation_workforce = check_patch_modify_product_body_installation_workforce(_installation_workforce)




        ntd_mac_address = d.pop("ntdMacAddress", UNSET)

        ntd_serial_number = d.pop("ntdSerialNumber", UNSET)

        _ntd_type = d.pop("ntdType", UNSET)
        ntd_type: PatchModifyProductBodyNtdType | Unset
        if isinstance(_ntd_type,  Unset):
            ntd_type = UNSET
        else:
            ntd_type = check_patch_modify_product_body_ntd_type(_ntd_type)




        _port_id = d.pop("portId", UNSET)
        port_id: PatchModifyProductBodyPortId | Unset
        if isinstance(_port_id,  Unset):
            port_id = UNSET
        else:
            port_id = check_patch_modify_product_body_port_id(_port_id)




        _speed_and_duplex = d.pop("speedAndDuplex", UNSET)
        speed_and_duplex: PatchModifyProductBodySpeedAndDuplex | Unset
        if isinstance(_speed_and_duplex,  Unset):
            speed_and_duplex = UNSET
        else:
            speed_and_duplex = check_patch_modify_product_body_speed_and_duplex(_speed_and_duplex)




        after_hours = d.pop("afterHours", UNSET)

        patch_modify_product_body = cls(
            product_sku=product_sku,
            service_restoration_sla=service_restoration_sla,
            stability_profile=stability_profile,
            vlan_id=vlan_id,
            wiring_isolation=wiring_isolation,
            appointment_ref=appointment_ref,
            end_user_ref=end_user_ref,
            customer_required_date=customer_required_date,
            remove_battery_backup=remove_battery_backup,
            installation_workforce=installation_workforce,
            ntd_mac_address=ntd_mac_address,
            ntd_serial_number=ntd_serial_number,
            ntd_type=ntd_type,
            port_id=port_id,
            speed_and_duplex=speed_and_duplex,
            after_hours=after_hours,
        )


        patch_modify_product_body.additional_properties = d
        return patch_modify_product_body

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
