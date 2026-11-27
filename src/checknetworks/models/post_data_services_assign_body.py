from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PostDataServicesAssignBody")



@_attrs_define
class PostDataServicesAssignBody:
    """ 
        Attributes:
            end_user (None | str): The end user to link the services to, by its public number. Send null to unlink them. The
                field is required, so we never read an omitted field as "unlink". Example: 100042.
            services (list[str]): The services, each by its product reference (an NBN PRI or an Opticomm product) or its
                service reference (an AVC), as `GET /data/services` returns them. Example: ['PRI000012345678',
                'AVC000087654321'].
     """

    end_user: None | str
    services: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user: None | str
        end_user = self.end_user

        services = self.services




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "services": services,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        services = cast(list[str], d.pop("services"))


        post_data_services_assign_body = cls(
            end_user=end_user,
            services=services,
        )


        post_data_services_assign_body.additional_properties = d
        return post_data_services_assign_body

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
