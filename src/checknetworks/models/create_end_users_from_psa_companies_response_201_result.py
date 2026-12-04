from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_from_psa_company import EndUserFromPsaCompany





T = TypeVar("T", bound="CreateEndUsersFromPsaCompaniesResponse201Result")



@_attrs_define
class CreateEndUsersFromPsaCompaniesResponse201Result:
    """ 
        Attributes:
            created (list[EndUserFromPsaCompany] | Unset):
            matched (list[EndUserFromPsaCompany] | Unset):
            skipped (list[str] | Unset):
     """

    created: list[EndUserFromPsaCompany] | Unset = UNSET
    matched: list[EndUserFromPsaCompany] | Unset = UNSET
    skipped: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_from_psa_company import EndUserFromPsaCompany # noqa: PLC0415
        created: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = []
            for created_item_data in self.created:
                created_item = created_item_data.to_dict()
                created.append(created_item)



        matched: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.matched, Unset):
            matched = []
            for matched_item_data in self.matched:
                matched_item = matched_item_data.to_dict()
                matched.append(matched_item)



        skipped: list[str] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = self.skipped




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if created is not UNSET:
            field_dict["created"] = created
        if matched is not UNSET:
            field_dict["matched"] = matched
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_from_psa_company import EndUserFromPsaCompany # noqa: PLC0415
        d = dict(src_dict)
        _created = d.pop("created", UNSET)
        created: list[EndUserFromPsaCompany] | Unset = UNSET
        if _created is not UNSET:
            created = []
            for created_item_data in _created:
                created_item = EndUserFromPsaCompany.from_dict(created_item_data)



                created.append(created_item)


        _matched = d.pop("matched", UNSET)
        matched: list[EndUserFromPsaCompany] | Unset = UNSET
        if _matched is not UNSET:
            matched = []
            for matched_item_data in _matched:
                matched_item = EndUserFromPsaCompany.from_dict(matched_item_data)



                matched.append(matched_item)


        skipped = cast(list[str], d.pop("skipped", UNSET))


        create_end_users_from_psa_companies_response_201_result = cls(
            created=created,
            matched=matched,
            skipped=skipped,
        )


        create_end_users_from_psa_companies_response_201_result.additional_properties = d
        return create_end_users_from_psa_companies_response_201_result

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
