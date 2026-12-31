from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.hardship_discussion import HardshipDiscussion





T = TypeVar("T", bound="GetEndUserHardshipDiscussionResponse200Result")



@_attrs_define
class GetEndUserHardshipDiscussionResponse200Result:
    """ 
        Attributes:
            in_discussion (bool): Whether one is open now.
            discussions (list[HardshipDiscussion]):
     """

    in_discussion: bool
    discussions: list[HardshipDiscussion]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_discussion import HardshipDiscussion # noqa: PLC0415
        in_discussion = self.in_discussion

        discussions = []
        for discussions_item_data in self.discussions:
            discussions_item = discussions_item_data.to_dict()
            discussions.append(discussions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "inDiscussion": in_discussion,
            "discussions": discussions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_discussion import HardshipDiscussion # noqa: PLC0415
        d = dict(src_dict)
        in_discussion = d.pop("inDiscussion")

        discussions = []
        _discussions = d.pop("discussions")
        for discussions_item_data in (_discussions):
            discussions_item = HardshipDiscussion.from_dict(discussions_item_data)



            discussions.append(discussions_item)


        get_end_user_hardship_discussion_response_200_result = cls(
            in_discussion=in_discussion,
            discussions=discussions,
        )


        get_end_user_hardship_discussion_response_200_result.additional_properties = d
        return get_end_user_hardship_discussion_response_200_result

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
