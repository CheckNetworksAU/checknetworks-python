from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EndUserFromPsaCompany")



@_attrs_define
class EndUserFromPsaCompany:
    """ An end user made from, or matched to, a company in your PSA.

        Attributes:
            company_id (None | str | Unset):  Example: 1042.
            end_user (str | Unset): The end user's number. Example: SA123456.
            name (str | Unset):  Example: Acme Pty Ltd.
     """

    company_id: None | str | Unset = UNSET
    end_user: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        company_id: None | str | Unset
        if isinstance(self.company_id, Unset):
            company_id = UNSET
        else:
            company_id = self.company_id

        end_user = self.end_user

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if company_id is not UNSET:
            field_dict["companyId"] = company_id
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_company_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_id = _parse_company_id(d.pop("companyId", UNSET))


        end_user = d.pop("endUser", UNSET)

        name = d.pop("name", UNSET)

        end_user_from_psa_company = cls(
            company_id=company_id,
            end_user=end_user,
            name=name,
        )


        end_user_from_psa_company.additional_properties = d
        return end_user_from_psa_company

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
