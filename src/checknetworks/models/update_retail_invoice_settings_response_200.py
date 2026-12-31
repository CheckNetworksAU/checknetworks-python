from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.retail_invoice_settings import RetailInvoiceSettings





T = TypeVar("T", bound="UpdateRetailInvoiceSettingsResponse200")



@_attrs_define
class UpdateRetailInvoiceSettingsResponse200:
    """ 
        Attributes:
            result (RetailInvoiceSettings | Unset): The settings printed on every invoice to your end users, and the day new
                end users are billed on, as Retail Settings sets them in the portal. The logo is set under the portal's branding
                and domain settings, not here.
     """

    result: RetailInvoiceSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_invoice_settings import RetailInvoiceSettings # noqa: PLC0415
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
        from ..models.retail_invoice_settings import RetailInvoiceSettings # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: RetailInvoiceSettings | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = RetailInvoiceSettings.from_dict(_result)




        update_retail_invoice_settings_response_200 = cls(
            result=result,
        )


        update_retail_invoice_settings_response_200.additional_properties = d
        return update_retail_invoice_settings_response_200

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
