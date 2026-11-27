from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.list_payment_methods_response_200_results_item import ListPaymentMethodsResponse200ResultsItem





T = TypeVar("T", bound="ListPaymentMethodsResponse200")



@_attrs_define
class ListPaymentMethodsResponse200:
    """ 
        Attributes:
            results (list[ListPaymentMethodsResponse200ResultsItem] | Unset):
            autopay_method_id (None | Unset | UUID): The `id` of the method autopay charges, or null when autopay is off.
     """

    results: list[ListPaymentMethodsResponse200ResultsItem] | Unset = UNSET
    autopay_method_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_payment_methods_response_200_results_item import ListPaymentMethodsResponse200ResultsItem # noqa: PLC0415
        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)



        autopay_method_id: None | str | Unset
        if isinstance(self.autopay_method_id, Unset):
            autopay_method_id = UNSET
        elif isinstance(self.autopay_method_id, UUID):
            autopay_method_id = str(self.autopay_method_id)
        else:
            autopay_method_id = self.autopay_method_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if results is not UNSET:
            field_dict["results"] = results
        if autopay_method_id is not UNSET:
            field_dict["autopayMethodId"] = autopay_method_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_payment_methods_response_200_results_item import ListPaymentMethodsResponse200ResultsItem # noqa: PLC0415
        d = dict(src_dict)
        _results = d.pop("results", UNSET)
        results: list[ListPaymentMethodsResponse200ResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = ListPaymentMethodsResponse200ResultsItem.from_dict(results_item_data)



                results.append(results_item)


        def _parse_autopay_method_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                autopay_method_id_type_0 = UUID(data)



                return autopay_method_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        autopay_method_id = _parse_autopay_method_id(d.pop("autopayMethodId", UNSET))


        list_payment_methods_response_200 = cls(
            results=results,
            autopay_method_id=autopay_method_id,
        )


        list_payment_methods_response_200.additional_properties = d
        return list_payment_methods_response_200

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
