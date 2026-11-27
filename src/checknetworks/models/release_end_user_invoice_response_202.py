from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.release_end_user_invoice_response_202_result import ReleaseEndUserInvoiceResponse202Result





T = TypeVar("T", bound="ReleaseEndUserInvoiceResponse202")



@_attrs_define
class ReleaseEndUserInvoiceResponse202:
    """ 
        Attributes:
            result (ReleaseEndUserInvoiceResponse202Result | Unset):
     """

    result: ReleaseEndUserInvoiceResponse202Result | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.release_end_user_invoice_response_202_result import ReleaseEndUserInvoiceResponse202Result # noqa: PLC0415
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
        from ..models.release_end_user_invoice_response_202_result import ReleaseEndUserInvoiceResponse202Result # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: ReleaseEndUserInvoiceResponse202Result | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = ReleaseEndUserInvoiceResponse202Result.from_dict(_result)




        release_end_user_invoice_response_202 = cls(
            result=result,
        )


        release_end_user_invoice_response_202.additional_properties = d
        return release_end_user_invoice_response_202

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
