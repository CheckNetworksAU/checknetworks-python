from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetApiRootResponse200")



@_attrs_define
class GetApiRootResponse200:
    """ 
        Attributes:
            service (str):  Example: Check Networks API.
            version (str):  Example: v2.0.
            documentation (str): Path to this reference on the same host. Example: /docs.
            openapi (str): Path to this reference's OpenAPI document, bundled as JSON. Example: /docs/openapi.json.
            token_endpoint (str):  Example: /oauth/token.
     """

    service: str
    version: str
    documentation: str
    openapi: str
    token_endpoint: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service = self.service

        version = self.version

        documentation = self.documentation

        openapi = self.openapi

        token_endpoint = self.token_endpoint


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "service": service,
            "version": version,
            "documentation": documentation,
            "openapi": openapi,
            "token_endpoint": token_endpoint,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service = d.pop("service")

        version = d.pop("version")

        documentation = d.pop("documentation")

        openapi = d.pop("openapi")

        token_endpoint = d.pop("token_endpoint")

        get_api_root_response_200 = cls(
            service=service,
            version=version,
            documentation=documentation,
            openapi=openapi,
            token_endpoint=token_endpoint,
        )


        get_api_root_response_200.additional_properties = d
        return get_api_root_response_200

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
