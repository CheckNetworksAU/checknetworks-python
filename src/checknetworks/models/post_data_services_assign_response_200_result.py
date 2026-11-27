from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.post_data_services_assign_response_200_result_items_item import PostDataServicesAssignResponse200ResultItemsItem





T = TypeVar("T", bound="PostDataServicesAssignResponse200Result")



@_attrs_define
class PostDataServicesAssignResponse200Result:
    """ 
        Attributes:
            end_user (None | str): The end user the services were linked to; null when they were unlinked.
            items (list[PostDataServicesAssignResponse200ResultItemsItem]):
     """

    end_user: None | str
    items: list[PostDataServicesAssignResponse200ResultItemsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_data_services_assign_response_200_result_items_item import PostDataServicesAssignResponse200ResultItemsItem # noqa: PLC0415
        end_user: None | str
        end_user = self.end_user

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_data_services_assign_response_200_result_items_item import PostDataServicesAssignResponse200ResultItemsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = PostDataServicesAssignResponse200ResultItemsItem.from_dict(items_item_data)



            items.append(items_item)


        post_data_services_assign_response_200_result = cls(
            end_user=end_user,
            items=items,
        )


        post_data_services_assign_response_200_result.additional_properties = d
        return post_data_services_assign_response_200_result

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
