from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_agreement import EndUserAgreement
  from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord





T = TypeVar("T", bound="ListEndUserAgreementsResponse200")



@_attrs_define
class ListEndUserAgreementsResponse200:
    """ 
        Attributes:
            results (list[EndUserAgreement]):
            withdrawn (list[EndUserWithdrawnRecord]): Agreements you withdrew because they were saved in error, newest
                first.
     """

    results: list[EndUserAgreement]
    withdrawn: list[EndUserWithdrawnRecord]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_agreement import EndUserAgreement # noqa: PLC0415
        from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord # noqa: PLC0415
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        withdrawn = []
        for withdrawn_item_data in self.withdrawn:
            withdrawn_item = withdrawn_item_data.to_dict()
            withdrawn.append(withdrawn_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "withdrawn": withdrawn,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_agreement import EndUserAgreement # noqa: PLC0415
        from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord # noqa: PLC0415
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = EndUserAgreement.from_dict(results_item_data)



            results.append(results_item)


        withdrawn = []
        _withdrawn = d.pop("withdrawn")
        for withdrawn_item_data in (_withdrawn):
            withdrawn_item = EndUserWithdrawnRecord.from_dict(withdrawn_item_data)



            withdrawn.append(withdrawn_item)


        list_end_user_agreements_response_200 = cls(
            results=results,
            withdrawn=withdrawn,
        )


        list_end_user_agreements_response_200.additional_properties = d
        return list_end_user_agreements_response_200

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
