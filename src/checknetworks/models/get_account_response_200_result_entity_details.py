from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetAccountResponse200ResultEntityDetails")



@_attrs_define
class GetAccountResponse200ResultEntityDetails:
    """ Your legal entity details as recorded with Check Networks.

        Attributes:
            legal_name (str | Unset): Your entity's legal name.
            business_name (None | str | Unset): Your entity's trading name. Null when you trade under your legal name.
            abn (None | str | Unset): Your entity's ABN. Only valid for AU clients. Null when we hold none.
            acn (None | str | Unset): Your entity's ACN. Only valid for AU clients. Null when we hold none.
            entity_type (None | str | Unset): Your entity type, such as `company`, `sole_trader`, `partnership`, `trust`,
                `government` or `other`. Null when it is not recorded.
     """

    legal_name: str | Unset = UNSET
    business_name: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    acn: None | str | Unset = UNSET
    entity_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        legal_name = self.legal_name

        business_name: None | str | Unset
        if isinstance(self.business_name, Unset):
            business_name = UNSET
        else:
            business_name = self.business_name

        abn: None | str | Unset
        if isinstance(self.abn, Unset):
            abn = UNSET
        else:
            abn = self.abn

        acn: None | str | Unset
        if isinstance(self.acn, Unset):
            acn = UNSET
        else:
            acn = self.acn

        entity_type: None | str | Unset
        if isinstance(self.entity_type, Unset):
            entity_type = UNSET
        else:
            entity_type = self.entity_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if legal_name is not UNSET:
            field_dict["legalName"] = legal_name
        if business_name is not UNSET:
            field_dict["businessName"] = business_name
        if abn is not UNSET:
            field_dict["abn"] = abn
        if acn is not UNSET:
            field_dict["acn"] = acn
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        legal_name = d.pop("legalName", UNSET)

        def _parse_business_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_name = _parse_business_name(d.pop("businessName", UNSET))


        def _parse_abn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abn = _parse_abn(d.pop("abn", UNSET))


        def _parse_acn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acn = _parse_acn(d.pop("acn", UNSET))


        def _parse_entity_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entity_type = _parse_entity_type(d.pop("entityType", UNSET))


        get_account_response_200_result_entity_details = cls(
            legal_name=legal_name,
            business_name=business_name,
            abn=abn,
            acn=acn,
            entity_type=entity_type,
        )


        get_account_response_200_result_entity_details.additional_properties = d
        return get_account_response_200_result_entity_details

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
