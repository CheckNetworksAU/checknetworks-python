from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_end_user_invoice_group_services_body_services_item_service_type import check_set_end_user_invoice_group_services_body_services_item_service_type
from ..models.set_end_user_invoice_group_services_body_services_item_service_type import SetEndUserInvoiceGroupServicesBodyServicesItemServiceType
from typing import cast






T = TypeVar("T", bound="SetEndUserInvoiceGroupServicesBodyServicesItem")



@_attrs_define
class SetEndUserInvoiceGroupServicesBodyServicesItem:
    """ 
        Attributes:
            service_type (SetEndUserInvoiceGroupServicesBodyServicesItemServiceType):
            service_ref (str):
     """

    service_type: SetEndUserInvoiceGroupServicesBodyServicesItemServiceType
    service_ref: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_ref = self.service_ref


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceRef": service_ref,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_type = check_set_end_user_invoice_group_services_body_services_item_service_type(d.pop("serviceType"))




        service_ref = d.pop("serviceRef")

        set_end_user_invoice_group_services_body_services_item = cls(
            service_type=service_type,
            service_ref=service_ref,
        )


        set_end_user_invoice_group_services_body_services_item.additional_properties = d
        return set_end_user_invoice_group_services_body_services_item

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
