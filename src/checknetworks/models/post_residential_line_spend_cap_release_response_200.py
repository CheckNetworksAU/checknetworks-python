from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.residential_line_settings import ResidentialLineSettings





T = TypeVar("T", bound="PostResidentialLineSpendCapReleaseResponse200")



@_attrs_define
class PostResidentialLineSpendCapReleaseResponse200:
    """ 
        Attributes:
            result (ResidentialLineSettings): A residential line's call settings. Its end user can change the same settings
                from the phone with star codes. They are *72 and *73 for forwarding, and *78 and *79 for Do Not Disturb.
     """

    result: ResidentialLineSettings
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.residential_line_settings import ResidentialLineSettings # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.residential_line_settings import ResidentialLineSettings # noqa: PLC0415
        d = dict(src_dict)
        result = ResidentialLineSettings.from_dict(d.pop("result"))




        post_residential_line_spend_cap_release_response_200 = cls(
            result=result,
        )


        post_residential_line_spend_cap_release_response_200.additional_properties = d
        return post_residential_line_spend_cap_release_response_200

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
