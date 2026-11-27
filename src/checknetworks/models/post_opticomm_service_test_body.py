from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_opticomm_service_test_body_service_ref import PostOpticommServiceTestBodyServiceRef
  from ..models.post_opticomm_service_test_body_test_specification_ref import PostOpticommServiceTestBodyTestSpecificationRef





T = TypeVar("T", bound="PostOpticommServiceTestBody")



@_attrs_define
class PostOpticommServiceTestBody:
    """ 
        Attributes:
            service_ref (PostOpticommServiceTestBodyServiceRef):
            test_specification_ref (PostOpticommServiceTestBodyTestSpecificationRef):
            external_id (str | Unset): Your reference for the test.
     """

    service_ref: PostOpticommServiceTestBodyServiceRef
    test_specification_ref: PostOpticommServiceTestBodyTestSpecificationRef
    external_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_opticomm_service_test_body_service_ref import PostOpticommServiceTestBodyServiceRef # noqa: PLC0415
        from ..models.post_opticomm_service_test_body_test_specification_ref import PostOpticommServiceTestBodyTestSpecificationRef # noqa: PLC0415
        service_ref = self.service_ref.to_dict()

        test_specification_ref = self.test_specification_ref.to_dict()

        external_id = self.external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceRef": service_ref,
            "testSpecificationRef": test_specification_ref,
        })
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_opticomm_service_test_body_service_ref import PostOpticommServiceTestBodyServiceRef # noqa: PLC0415
        from ..models.post_opticomm_service_test_body_test_specification_ref import PostOpticommServiceTestBodyTestSpecificationRef # noqa: PLC0415
        d = dict(src_dict)
        service_ref = PostOpticommServiceTestBodyServiceRef.from_dict(d.pop("serviceRef"))




        test_specification_ref = PostOpticommServiceTestBodyTestSpecificationRef.from_dict(d.pop("testSpecificationRef"))




        external_id = d.pop("externalId", UNSET)

        post_opticomm_service_test_body = cls(
            service_ref=service_ref,
            test_specification_ref=test_specification_ref,
            external_id=external_id,
        )


        post_opticomm_service_test_body.additional_properties = d
        return post_opticomm_service_test_body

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
