from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.partner_commission_run import PartnerCommissionRun





T = TypeVar("T", bound="ListPartnerCommissionRunsResponse200")



@_attrs_define
class ListPartnerCommissionRunsResponse200:
    """ 
        Attributes:
            total (int | Unset):
            page (int | Unset):
            per_page (int | Unset):
            gst_shown (bool | Unset): Whether the portal shows these figures with GST.
            results (list[PartnerCommissionRun] | Unset):
     """

    total: int | Unset = UNSET
    page: int | Unset = UNSET
    per_page: int | Unset = UNSET
    gst_shown: bool | Unset = UNSET
    results: list[PartnerCommissionRun] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_commission_run import PartnerCommissionRun # noqa: PLC0415
        total = self.total

        page = self.page

        per_page = self.per_page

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
        if total is not UNSET:
            field_dict["total"] = total
        if page is not UNSET:
            field_dict["page"] = page
        if per_page is not UNSET:
            field_dict["perPage"] = per_page
        if gst_shown is not UNSET:
            field_dict["gstShown"] = gst_shown
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_commission_run import PartnerCommissionRun # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        page = d.pop("page", UNSET)

        per_page = d.pop("perPage", UNSET)

        gst_shown = d.pop("gstShown", UNSET)

        _results = d.pop("results", UNSET)
        results: list[PartnerCommissionRun] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = PartnerCommissionRun.from_dict(results_item_data)



                results.append(results_item)


        list_partner_commission_runs_response_200 = cls(
            total=total,
            page=page,
            per_page=per_page,
            gst_shown=gst_shown,
            results=results,
        )


        list_partner_commission_runs_response_200.additional_properties = d
        return list_partner_commission_runs_response_200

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
