from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.colocation_visit import ColocationVisit





T = TypeVar("T", bound="CreateColocationVisitResponse201")



@_attrs_define
class CreateColocationVisitResponse201:
    """ 
        Attributes:
            result (ColocationVisit): A site visit to one of your colocation services: who is coming, the day and the window
                they arrive in, on the site's Brisbane clock, and where we are with it. We raise a `site_visit` ticket for each
                one, and approve or decline it there. Visits are supervised, and each visitor needs photo ID that matches the
                name on your list.
     """

    result: ColocationVisit
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_visit import ColocationVisit # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_visit import ColocationVisit # noqa: PLC0415
        d = dict(src_dict)
        result = ColocationVisit.from_dict(d.pop("result"))




        create_colocation_visit_response_201 = cls(
            result=result,
        )


        create_colocation_visit_response_201.additional_properties = d
        return create_colocation_visit_response_201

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
