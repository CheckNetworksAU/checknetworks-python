from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_realized_entry_action import check_opticomm_realized_entry_action
from ..models.opticomm_realized_entry_action import OpticommRealizedEntryAction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_order_product import OpticommOrderProduct





T = TypeVar("T", bound="OpticommRealizedEntry")



@_attrs_define
class OpticommRealizedEntry:
    """ A realised resource / service entry on an Opticomm order.

        Attributes:
            id (str | Unset): Identifier of the entry (sequence number where the carrier assigns one).
            action (OpticommRealizedEntryAction | Unset):
            product (OpticommOrderProduct | Unset): A product / resource / service record inside an Opticomm order — the
                carrier's own record shape, minus Check Networks' upstream account and interconnect identifiers.
            bandwidth_profile (str | Unset): The requested Bandwidth Product SKU (service entries). Example: Opt-
                WSL3-500-50.
            osa_id (str | Unset):
            oac_type (str | Unset):
            ovc_type (str | Unset):
            tc_1_bandwidth_profile (str | Unset):
            tc_4_bandwidth_profile (str | Unset):
            interface_type (str | Unset):
     """

    id: str | Unset = UNSET
    action: OpticommRealizedEntryAction | Unset = UNSET
    product: OpticommOrderProduct | Unset = UNSET
    bandwidth_profile: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    oac_type: str | Unset = UNSET
    ovc_type: str | Unset = UNSET
    tc_1_bandwidth_profile: str | Unset = UNSET
    tc_4_bandwidth_profile: str | Unset = UNSET
    interface_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_order_product import OpticommOrderProduct # noqa: PLC0415
        id = self.id

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product, Unset):
            product = self.product.to_dict()

        bandwidth_profile = self.bandwidth_profile

        osa_id = self.osa_id

        oac_type = self.oac_type

        ovc_type = self.ovc_type

        tc_1_bandwidth_profile = self.tc_1_bandwidth_profile

        tc_4_bandwidth_profile = self.tc_4_bandwidth_profile

        interface_type = self.interface_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if action is not UNSET:
            field_dict["action"] = action
        if product is not UNSET:
            field_dict["product"] = product
        if bandwidth_profile is not UNSET:
            field_dict["bandwidthProfile"] = bandwidth_profile
        if osa_id is not UNSET:
            field_dict["osaId"] = osa_id
        if oac_type is not UNSET:
            field_dict["oacType"] = oac_type
        if ovc_type is not UNSET:
            field_dict["ovcType"] = ovc_type
        if tc_1_bandwidth_profile is not UNSET:
            field_dict["tc1BandwidthProfile"] = tc_1_bandwidth_profile
        if tc_4_bandwidth_profile is not UNSET:
            field_dict["tc4BandwidthProfile"] = tc_4_bandwidth_profile
        if interface_type is not UNSET:
            field_dict["interfaceType"] = interface_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_order_product import OpticommOrderProduct # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _action = d.pop("action", UNSET)
        action: OpticommRealizedEntryAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_opticomm_realized_entry_action(_action)




        _product = d.pop("product", UNSET)
        product: OpticommOrderProduct | Unset
        if isinstance(_product,  Unset):
            product = UNSET
        else:
            product = OpticommOrderProduct.from_dict(_product)




        bandwidth_profile = d.pop("bandwidthProfile", UNSET)

        osa_id = d.pop("osaId", UNSET)

        oac_type = d.pop("oacType", UNSET)

        ovc_type = d.pop("ovcType", UNSET)

        tc_1_bandwidth_profile = d.pop("tc1BandwidthProfile", UNSET)

        tc_4_bandwidth_profile = d.pop("tc4BandwidthProfile", UNSET)

        interface_type = d.pop("interfaceType", UNSET)

        opticomm_realized_entry = cls(
            id=id,
            action=action,
            product=product,
            bandwidth_profile=bandwidth_profile,
            osa_id=osa_id,
            oac_type=oac_type,
            ovc_type=ovc_type,
            tc_1_bandwidth_profile=tc_1_bandwidth_profile,
            tc_4_bandwidth_profile=tc_4_bandwidth_profile,
            interface_type=interface_type,
        )


        opticomm_realized_entry.additional_properties = d
        return opticomm_realized_entry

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
