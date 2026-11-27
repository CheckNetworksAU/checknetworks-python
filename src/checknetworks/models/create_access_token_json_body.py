from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_access_token_json_body_grant_type import check_create_access_token_json_body_grant_type
from ..models.create_access_token_json_body_grant_type import CreateAccessTokenJsonBodyGrantType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateAccessTokenJsonBody")



@_attrs_define
class CreateAccessTokenJsonBody:
    """ 
        Attributes:
            grant_type (CreateAccessTokenJsonBodyGrantType): `client_credentials` for an API key. An OAuth app sends
                `authorization_code` to exchange a code, and `refresh_token` to refresh.
            code (str | Unset): The code from the consent screen (`authorization_code` only). Lasts ten minutes and works
                once.
            redirect_uri (str | Unset): The redirect URI the code was issued for (`authorization_code` only).
            code_verifier (str | Unset): The PKCE verifier whose S256 hash the authorise step was sent (`authorization_code`
                only).
            refresh_token (str | Unset): The app's latest refresh token (`refresh_token` only).
            client_id (str | Unset): Your API Client's id, from the Wholesale Portal. Required, here or as the user of an
                `Authorization: Basic` header (RFC 6749 2.3.1) with `client_secret` as its password.
            client_secret (str | Unset): Your API Client's secret. Shown once when the client is created; if it is lost,
                rotate it in the portal. A production secret starts `cn_live_` and a sandbox one `cn_test_`. Required, here or
                in an `Authorization: Basic` header.
            scope (str | Unset): Space-separated; ask for the scopes the token needs. A token requested without a scope
                carries none, and every endpoint refuses it with `403`. Example: voice:read voice:update.
     """

    grant_type: CreateAccessTokenJsonBodyGrantType
    code: str | Unset = UNSET
    redirect_uri: str | Unset = UNSET
    code_verifier: str | Unset = UNSET
    refresh_token: str | Unset = UNSET
    client_id: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    scope: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        grant_type: str = self.grant_type

        code = self.code

        redirect_uri = self.redirect_uri

        code_verifier = self.code_verifier

        refresh_token = self.refresh_token

        client_id = self.client_id

        client_secret = self.client_secret

        scope = self.scope


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "grant_type": grant_type,
        })
        if code is not UNSET:
            field_dict["code"] = code
        if redirect_uri is not UNSET:
            field_dict["redirect_uri"] = redirect_uri
        if code_verifier is not UNSET:
            field_dict["code_verifier"] = code_verifier
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grant_type = check_create_access_token_json_body_grant_type(d.pop("grant_type"))




        code = d.pop("code", UNSET)

        redirect_uri = d.pop("redirect_uri", UNSET)

        code_verifier = d.pop("code_verifier", UNSET)

        refresh_token = d.pop("refresh_token", UNSET)

        client_id = d.pop("client_id", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        scope = d.pop("scope", UNSET)

        create_access_token_json_body = cls(
            grant_type=grant_type,
            code=code,
            redirect_uri=redirect_uri,
            code_verifier=code_verifier,
            refresh_token=refresh_token,
            client_id=client_id,
            client_secret=client_secret,
            scope=scope,
        )


        create_access_token_json_body.additional_properties = d
        return create_access_token_json_body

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
