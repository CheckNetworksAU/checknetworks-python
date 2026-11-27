from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.invoice_group import InvoiceGroup





T = TypeVar("T", bound="SetEndUserInvoiceGroupServicesResponse200")



@_attrs_define
class SetEndUserInvoiceGroupServicesResponse200:
    """ 
        Attributes:
            result (InvoiceGroup | Unset): A named section of an invoice, such as a site, a department or a cost centre. The
                account's own groups section our invoice to you. An end user's groups section the invoices you send that end
                user. Changes apply from the next invoice. An issued invoice keeps the groups as they were.
     """

    result: InvoiceGroup | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.invoice_group import InvoiceGroup # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_group import InvoiceGroup # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: InvoiceGroup | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = InvoiceGroup.from_dict(_result)




        set_end_user_invoice_group_services_response_200 = cls(
            result=result,
        )


        set_end_user_invoice_group_services_response_200.additional_properties = d
        return set_end_user_invoice_group_services_response_200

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
