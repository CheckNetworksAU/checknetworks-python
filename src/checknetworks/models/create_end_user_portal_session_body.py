from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_portal_session_body_landing import check_create_end_user_portal_session_body_landing
from ..models.create_end_user_portal_session_body_landing import CreateEndUserPortalSessionBodyLanding
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateEndUserPortalSessionBody")



@_attrs_define
class CreateEndUserPortalSessionBody:
    """ 
        Attributes:
            portal_user (UUID): The login to sign in as, by its `id` (a uuid) from List End-User Logins.
            landing (CreateEndUserPortalSessionBodyLanding | Unset): The page the link opens. Default: 'dashboard'.
            invoice_id (str | Unset): The bill to open, by its `id` (a ULID) on the end-user invoice calls. Required for
                `bill`, and we take it only with `bill`. Example: 01jd3z6r9k2m4n8p0q5s7t1v3w.
            assignment_id (UUID | Unset): The service to open, by its `assignmentId` (a uuid) from List an End User's
                Services. Required for `service`, and we take it only with `service`.
            return_url (None | str | Unset): Optional. Where to send the end user once signed in, instead of `landing`. An
                `https` URL on your own website's host or your end-user portal's domain. Example:
                https://www.example.com.au/account/paid.
     """

    portal_user: UUID
    landing: CreateEndUserPortalSessionBodyLanding | Unset = 'dashboard'
    invoice_id: str | Unset = UNSET
    assignment_id: UUID | Unset = UNSET
    return_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        portal_user = str(self.portal_user)

        landing: str | Unset = UNSET
        if not isinstance(self.landing, Unset):
            landing = self.landing


        invoice_id = self.invoice_id

        assignment_id: str | Unset = UNSET
        if not isinstance(self.assignment_id, Unset):
            assignment_id = str(self.assignment_id)

        return_url: None | str | Unset
        if isinstance(self.return_url, Unset):
            return_url = UNSET
        else:
            return_url = self.return_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portalUser": portal_user,
        })
        if landing is not UNSET:
            field_dict["landing"] = landing
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if assignment_id is not UNSET:
            field_dict["assignmentId"] = assignment_id
        if return_url is not UNSET:
            field_dict["returnUrl"] = return_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        portal_user = UUID(d.pop("portalUser"))




        _landing = d.pop("landing", UNSET)
        landing: CreateEndUserPortalSessionBodyLanding | Unset
        if isinstance(_landing,  Unset):
            landing = UNSET
        else:
            landing = check_create_end_user_portal_session_body_landing(_landing)




        invoice_id = d.pop("invoiceId", UNSET)

        _assignment_id = d.pop("assignmentId", UNSET)
        assignment_id: UUID | Unset
        if isinstance(_assignment_id,  Unset):
            assignment_id = UNSET
        else:
            assignment_id = UUID(_assignment_id)




        def _parse_return_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_url = _parse_return_url(d.pop("returnUrl", UNSET))


        create_end_user_portal_session_body = cls(
            portal_user=portal_user,
            landing=landing,
            invoice_id=invoice_id,
            assignment_id=assignment_id,
            return_url=return_url,
        )


        create_end_user_portal_session_body.additional_properties = d
        return create_end_user_portal_session_body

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
