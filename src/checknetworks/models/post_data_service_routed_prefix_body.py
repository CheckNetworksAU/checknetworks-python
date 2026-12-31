from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_routed_prefix_body_prefix_length import check_post_data_service_routed_prefix_body_prefix_length
from ..models.post_data_service_routed_prefix_body_prefix_length import PostDataServiceRoutedPrefixBodyPrefixLength
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostDataServiceRoutedPrefixBody")



@_attrs_define
class PostDataServiceRoutedPrefixBody:
    """ 
        Attributes:
            prefix_length (PostDataServiceRoutedPrefixBodyPrefixLength): The block's size: `32` is one address, `30` four,
                `29`
                eight, `28` sixteen and `27` thirty-two. Each is priced on
                its usable addresses, the block less two (1 for a single
                address), as your agreement prices it.
                 Example: 29.
            justification (None | str | Unset): What the addresses are for. Needed where the block takes the
                service to 16 or more extra addresses; we read it before we
                approve the request.
     """

    prefix_length: PostDataServiceRoutedPrefixBodyPrefixLength
    justification: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix_length: int = self.prefix_length

        justification: None | str | Unset
        if isinstance(self.justification, Unset):
            justification = UNSET
        else:
            justification = self.justification


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefixLength": prefix_length,
        })
        if justification is not UNSET:
            field_dict["justification"] = justification

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix_length = check_post_data_service_routed_prefix_body_prefix_length(d.pop("prefixLength"))




        def _parse_justification(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        justification = _parse_justification(d.pop("justification", UNSET))


        post_data_service_routed_prefix_body = cls(
            prefix_length=prefix_length,
            justification=justification,
        )


        post_data_service_routed_prefix_body.additional_properties = d
        return post_data_service_routed_prefix_body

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
