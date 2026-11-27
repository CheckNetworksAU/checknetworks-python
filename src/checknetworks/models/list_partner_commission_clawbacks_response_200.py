from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.partner_commission_clawback import PartnerCommissionClawback





T = TypeVar("T", bound="ListPartnerCommissionClawbacksResponse200")



@_attrs_define
class ListPartnerCommissionClawbacksResponse200:
    """ 
        Attributes:
            gst_shown (bool | Unset):
            results (list[PartnerCommissionClawback] | Unset):
     """

    gst_shown: bool | Unset = UNSET
    results: list[PartnerCommissionClawback] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_commission_clawback import PartnerCommissionClawback # noqa: PLC0415
        gst_shown = self.gst_shown

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if gst_shown is not UNSET:
            field_dict["gstShown"] = gst_shown
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_commission_clawback import PartnerCommissionClawback # noqa: PLC0415
        d = dict(src_dict)
        gst_shown = d.pop("gstShown", UNSET)

        _results = d.pop("results", UNSET)
        results: list[PartnerCommissionClawback] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = PartnerCommissionClawback.from_dict(results_item_data)



                results.append(results_item)


        list_partner_commission_clawbacks_response_200 = cls(
            gst_shown=gst_shown,
            results=results,
        )


        list_partner_commission_clawbacks_response_200.additional_properties = d
        return list_partner_commission_clawbacks_response_200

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
