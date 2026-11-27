from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_order_product_end_user_type import check_opticomm_order_product_end_user_type
from ..models.opticomm_order_product_end_user_type import OpticommOrderProductEndUserType
from ..models.opticomm_order_product_priority_assist import check_opticomm_order_product_priority_assist
from ..models.opticomm_order_product_priority_assist import OpticommOrderProductPriorityAssist
from ..models.opticomm_order_product_transfer_type import check_opticomm_order_product_transfer_type
from ..models.opticomm_order_product_transfer_type import OpticommOrderProductTransferType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_order_product_product_specification import OpticommOrderProductProductSpecification





T = TypeVar("T", bound="OpticommOrderProduct")



@_attrs_define
class OpticommOrderProduct:
    """ A product, resource or service record inside an Opticomm order. It has the carrier's own record shape, without our
    account and interconnect identifiers at Opticomm.

        Attributes:
            id (str | Unset): The product's identifier. It is the Product Instance (OPI #), NTD (OTD #), NTD port (OUI #) or
                access service (OAC #).
            referred_type (str | Unset): Indicates the (class) type of resource.
            product_specification (OpticommOrderProductProductSpecification | Unset):
            oui_type (str | Unset): OUI-V or OUI-D.
            port_id (Any | Unset): The NTD port number.
            transfer_type (OpticommOrderProductTransferType | Unset):
            customer_authority_date (str | Unset): The date customer authority was obtained (transfers).
            priority_assist (OpticommOrderProductPriorityAssist | Unset): The carrier's priority assist flag. On a Connect,
                we accept "Yes" only for a customer on our Priority Assistance register. That is the end user the order's top-
                level `endUser` names. When none is named, it is the account or your own end user, never another end user. Any
                other order is refused with a 422 on `priorityAssist` before anything is drafted.
            order_sla (str | Unset):  Example: Standard.
            end_user_type (OpticommOrderProductEndUserType | Unset):
            speed_and_duplex (str | Unset):  Example: 1000Mbps Auto Duplex.
            interface_type (str | Unset):  Example: 10/100/1000BASE-T.
            oui_transient_id (str | Unset):  Example: OUI-D2.
            oac_type (str | Unset):  Example: N:1.
            ovc_type (str | Unset):
            access_service_technology_type (str | Unset):  Example: FTTP.
            osa_id (str | Unset): The Opticomm Service Area (OSA #).
            bandwidth_profile (str | Unset): The Bandwidth Product SKU. Example: Opt-WSL3-500-50.
            bandwidth_limit (int | Unset):
            vlan_mode (str | Unset):
     """

    id: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    product_specification: OpticommOrderProductProductSpecification | Unset = UNSET
    oui_type: str | Unset = UNSET
    port_id: Any | Unset = UNSET
    transfer_type: OpticommOrderProductTransferType | Unset = UNSET
    customer_authority_date: str | Unset = UNSET
    priority_assist: OpticommOrderProductPriorityAssist | Unset = UNSET
    order_sla: str | Unset = UNSET
    end_user_type: OpticommOrderProductEndUserType | Unset = UNSET
    speed_and_duplex: str | Unset = UNSET
    interface_type: str | Unset = UNSET
    oui_transient_id: str | Unset = UNSET
    oac_type: str | Unset = UNSET
    ovc_type: str | Unset = UNSET
    access_service_technology_type: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    bandwidth_profile: str | Unset = UNSET
    bandwidth_limit: int | Unset = UNSET
    vlan_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_order_product_product_specification import OpticommOrderProductProductSpecification # noqa: PLC0415
        id = self.id

        referred_type = self.referred_type

        product_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = self.product_specification.to_dict()

        oui_type = self.oui_type

        port_id = self.port_id

        transfer_type: str | Unset = UNSET
        if not isinstance(self.transfer_type, Unset):
            transfer_type = self.transfer_type


        customer_authority_date = self.customer_authority_date

        priority_assist: str | Unset = UNSET
        if not isinstance(self.priority_assist, Unset):
            priority_assist = self.priority_assist


        order_sla = self.order_sla

        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        speed_and_duplex = self.speed_and_duplex

        interface_type = self.interface_type

        oui_transient_id = self.oui_transient_id

        oac_type = self.oac_type

        ovc_type = self.ovc_type

        access_service_technology_type = self.access_service_technology_type

        osa_id = self.osa_id

        bandwidth_profile = self.bandwidth_profile

        bandwidth_limit = self.bandwidth_limit

        vlan_mode = self.vlan_mode


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification
        if oui_type is not UNSET:
            field_dict["ouiType"] = oui_type
        if port_id is not UNSET:
            field_dict["portId"] = port_id
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if order_sla is not UNSET:
            field_dict["orderSla"] = order_sla
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if speed_and_duplex is not UNSET:
            field_dict["speedAndDuplex"] = speed_and_duplex
        if interface_type is not UNSET:
            field_dict["interfaceType"] = interface_type
        if oui_transient_id is not UNSET:
            field_dict["ouiTransientId"] = oui_transient_id
        if oac_type is not UNSET:
            field_dict["oacType"] = oac_type
        if ovc_type is not UNSET:
            field_dict["ovcType"] = ovc_type
        if access_service_technology_type is not UNSET:
            field_dict["accessServiceTechnologyType"] = access_service_technology_type
        if osa_id is not UNSET:
            field_dict["osaId"] = osa_id
        if bandwidth_profile is not UNSET:
            field_dict["bandwidthProfile"] = bandwidth_profile
        if bandwidth_limit is not UNSET:
            field_dict["bandwidth-limit"] = bandwidth_limit
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_order_product_product_specification import OpticommOrderProductProductSpecification # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: OpticommOrderProductProductSpecification | Unset
        if isinstance(_product_specification,  Unset):
            product_specification = UNSET
        else:
            product_specification = OpticommOrderProductProductSpecification.from_dict(_product_specification)




        oui_type = d.pop("ouiType", UNSET)

        port_id = d.pop("portId", UNSET)

        _transfer_type = d.pop("transferType", UNSET)
        transfer_type: OpticommOrderProductTransferType | Unset
        if isinstance(_transfer_type,  Unset):
            transfer_type = UNSET
        else:
            transfer_type = check_opticomm_order_product_transfer_type(_transfer_type)




        customer_authority_date = d.pop("customerAuthorityDate", UNSET)

        _priority_assist = d.pop("priorityAssist", UNSET)
        priority_assist: OpticommOrderProductPriorityAssist | Unset
        if isinstance(_priority_assist,  Unset):
            priority_assist = UNSET
        else:
            priority_assist = check_opticomm_order_product_priority_assist(_priority_assist)




        order_sla = d.pop("orderSla", UNSET)

        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: OpticommOrderProductEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_opticomm_order_product_end_user_type(_end_user_type)




        speed_and_duplex = d.pop("speedAndDuplex", UNSET)

        interface_type = d.pop("interfaceType", UNSET)

        oui_transient_id = d.pop("ouiTransientId", UNSET)

        oac_type = d.pop("oacType", UNSET)

        ovc_type = d.pop("ovcType", UNSET)

        access_service_technology_type = d.pop("accessServiceTechnologyType", UNSET)

        osa_id = d.pop("osaId", UNSET)

        bandwidth_profile = d.pop("bandwidthProfile", UNSET)

        bandwidth_limit = d.pop("bandwidth-limit", UNSET)

        vlan_mode = d.pop("vlanMode", UNSET)

        opticomm_order_product = cls(
            id=id,
            referred_type=referred_type,
            product_specification=product_specification,
            oui_type=oui_type,
            port_id=port_id,
            transfer_type=transfer_type,
            customer_authority_date=customer_authority_date,
            priority_assist=priority_assist,
            order_sla=order_sla,
            end_user_type=end_user_type,
            speed_and_duplex=speed_and_duplex,
            interface_type=interface_type,
            oui_transient_id=oui_transient_id,
            oac_type=oac_type,
            ovc_type=ovc_type,
            access_service_technology_type=access_service_technology_type,
            osa_id=osa_id,
            bandwidth_profile=bandwidth_profile,
            bandwidth_limit=bandwidth_limit,
            vlan_mode=vlan_mode,
        )


        opticomm_order_product.additional_properties = d
        return opticomm_order_product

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
