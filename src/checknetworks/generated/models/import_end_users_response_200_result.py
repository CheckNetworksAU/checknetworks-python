from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.import_end_users_response_200_result_problems_item import ImportEndUsersResponse200ResultProblemsItem





T = TypeVar("T", bound="ImportEndUsersResponse200Result")



@_attrs_define
class ImportEndUsersResponse200Result:
    """ 
        Attributes:
            validate_only (bool):
            total (int):
            would_create (int):
            would_skip (int): Rows an import would pass over or fail.
            problems (list[ImportEndUsersResponse200ResultProblemsItem]):
     """

    validate_only: bool
    total: int
    would_create: int
    would_skip: int
    problems: list[ImportEndUsersResponse200ResultProblemsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_end_users_response_200_result_problems_item import ImportEndUsersResponse200ResultProblemsItem # noqa: PLC0415
        validate_only = self.validate_only

        total = self.total

        would_create = self.would_create

        would_skip = self.would_skip

        problems = []
        for problems_item_data in self.problems:
            problems_item = problems_item_data.to_dict()
            problems.append(problems_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "validateOnly": validate_only,
            "total": total,
            "wouldCreate": would_create,
            "wouldSkip": would_skip,
            "problems": problems,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_end_users_response_200_result_problems_item import ImportEndUsersResponse200ResultProblemsItem # noqa: PLC0415
        d = dict(src_dict)
        validate_only = d.pop("validateOnly")

        total = d.pop("total")

        would_create = d.pop("wouldCreate")

        would_skip = d.pop("wouldSkip")

        problems = []
        _problems = d.pop("problems")
        for problems_item_data in (_problems):
            problems_item = ImportEndUsersResponse200ResultProblemsItem.from_dict(problems_item_data)



            problems.append(problems_item)


        import_end_users_response_200_result = cls(
            validate_only=validate_only,
            total=total,
            would_create=would_create,
            would_skip=would_skip,
            problems=problems,
        )


        import_end_users_response_200_result.additional_properties = d
        return import_end_users_response_200_result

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
