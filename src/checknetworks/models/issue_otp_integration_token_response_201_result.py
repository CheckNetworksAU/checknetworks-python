from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_otp_integration_token_response_201_result_scope import check_issue_otp_integration_token_response_201_result_scope
from ..models.issue_otp_integration_token_response_201_result_scope import IssueOtpIntegrationTokenResponse201ResultScope
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="IssueOtpIntegrationTokenResponse201Result")



@_attrs_define
class IssueOtpIntegrationTokenResponse201Result:
    """ 
        Attributes:
            integration_id (UUID): The integration's ID.
            token (str): The bearer token for `POST /otp`. Shown once.
            scope (IssueOtpIntegrationTokenResponse201ResultScope): The one scope it holds.
     """

    integration_id: UUID
    token: str
    scope: IssueOtpIntegrationTokenResponse201ResultScope
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        integration_id = str(self.integration_id)

        token = self.token

        scope: str = self.scope


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "integrationId": integration_id,
            "token": token,
            "scope": scope,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        integration_id = UUID(d.pop("integrationId"))




        token = d.pop("token")

        scope = check_issue_otp_integration_token_response_201_result_scope(d.pop("scope"))




        issue_otp_integration_token_response_201_result = cls(
            integration_id=integration_id,
            token=token,
            scope=scope,
        )


        issue_otp_integration_token_response_201_result.additional_properties = d
        return issue_otp_integration_token_response_201_result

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
