from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.overview_indicator_connectivity import check_overview_indicator_connectivity
from ..models.overview_indicator_connectivity import OverviewIndicatorConnectivity
from ..models.overview_indicator_performance import check_overview_indicator_performance
from ..models.overview_indicator_performance import OverviewIndicatorPerformance
from ..models.overview_indicator_stability import check_overview_indicator_stability
from ..models.overview_indicator_stability import OverviewIndicatorStability
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OverviewIndicator")



@_attrs_define
class OverviewIndicator:
    """ 
        Attributes:
            connectivity (OverviewIndicatorConnectivity | Unset):  Example: Amber.
            performance (OverviewIndicatorPerformance | Unset):  Example: Amber.
            stability (OverviewIndicatorStability | Unset):  Example: Amber.
     """

    connectivity: OverviewIndicatorConnectivity | Unset = UNSET
    performance: OverviewIndicatorPerformance | Unset = UNSET
    stability: OverviewIndicatorStability | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        connectivity: str | Unset = UNSET
        if not isinstance(self.connectivity, Unset):
            connectivity = self.connectivity


        performance: str | Unset = UNSET
        if not isinstance(self.performance, Unset):
            performance = self.performance


        stability: str | Unset = UNSET
        if not isinstance(self.stability, Unset):
            stability = self.stability



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if connectivity is not UNSET:
            field_dict["connectivity"] = connectivity
        if performance is not UNSET:
            field_dict["performance"] = performance
        if stability is not UNSET:
            field_dict["stability"] = stability

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _connectivity = d.pop("connectivity", UNSET)
        connectivity: OverviewIndicatorConnectivity | Unset
        if isinstance(_connectivity,  Unset):
            connectivity = UNSET
        else:
            connectivity = check_overview_indicator_connectivity(_connectivity)




        _performance = d.pop("performance", UNSET)
        performance: OverviewIndicatorPerformance | Unset
        if isinstance(_performance,  Unset):
            performance = UNSET
        else:
            performance = check_overview_indicator_performance(_performance)




        _stability = d.pop("stability", UNSET)
        stability: OverviewIndicatorStability | Unset
        if isinstance(_stability,  Unset):
            stability = UNSET
        else:
            stability = check_overview_indicator_stability(_stability)




        overview_indicator = cls(
            connectivity=connectivity,
            performance=performance,
            stability=stability,
        )


        overview_indicator.additional_properties = d
        return overview_indicator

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
