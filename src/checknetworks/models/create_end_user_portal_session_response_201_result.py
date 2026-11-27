from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_portal_session_response_201_result_landing import check_create_end_user_portal_session_response_201_result_landing
from ..models.create_end_user_portal_session_response_201_result_landing import CreateEndUserPortalSessionResponse201ResultLanding
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateEndUserPortalSessionResponse201Result")



@_attrs_define
class CreateEndUserPortalSessionResponse201Result:
    """ 
        Attributes:
            url (str): Send the end user here. It works once.
            expires_at (datetime.datetime):
            portal_user (UUID): The login it signs in as.
            landing (CreateEndUserPortalSessionResponse201ResultLanding):
            two_factor (bool): Whether the portal asks that login for its two-factor code before the page opens.
     """

    url: str
    expires_at: datetime.datetime
    portal_user: UUID
    landing: CreateEndUserPortalSessionResponse201ResultLanding
    two_factor: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_at = self.expires_at.isoformat()

        portal_user = str(self.portal_user)

        landing: str = self.landing

        two_factor = self.two_factor


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "expiresAt": expires_at,
            "portalUser": portal_user,
            "landing": landing,
            "twoFactor": two_factor,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        portal_user = UUID(d.pop("portalUser"))




        landing = check_create_end_user_portal_session_response_201_result_landing(d.pop("landing"))




        two_factor = d.pop("twoFactor")

        create_end_user_portal_session_response_201_result = cls(
            url=url,
            expires_at=expires_at,
            portal_user=portal_user,
            landing=landing,
            two_factor=two_factor,
        )


        create_end_user_portal_session_response_201_result.additional_properties = d
        return create_end_user_portal_session_response_201_result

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
