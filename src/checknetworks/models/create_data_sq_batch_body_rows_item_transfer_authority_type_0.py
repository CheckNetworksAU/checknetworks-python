from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_1 import check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_1
from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_1 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType1
from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_2_type_1 import check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_2_type_1
from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_2_type_1 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1
from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_3_type_1 import check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_3_type_1
from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_3_type_1 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateDataSqBatchBodyRowsItemTransferAuthorityType0")



@_attrs_define
class CreateDataSqBatchBodyRowsItemTransferAuthorityType0:
    """ For a transfer, who authorised it and how you checked them. It takes the fields of an order's `transferAuthority`.
    None is required here, but a row without all it needs does not become a draft order in the portal's bundles.

        Attributes:
            name (None | str | Unset): The full name of the person who authorised it.
            role (None | str | Unset): Their role on, or relationship to, the account.
            declared (bool | None | Unset): Whether they told you they are authorised to transfer the service.
            verified_by (CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType1 |
                CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1 |
                CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType3Type1 | None | Unset): How you verified them.
            verified_note (None | str | Unset): How, in words. Needed when `verifiedBy` is `other`.
     """

    name: None | str | Unset = UNSET
    role: None | str | Unset = UNSET
    declared: bool | None | Unset = UNSET
    verified_by: CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType3Type1 | None | Unset = UNSET
    verified_note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        declared: bool | None | Unset
        if isinstance(self.declared, Unset):
            declared = UNSET
        else:
            declared = self.declared

        verified_by: None | str | Unset
        if isinstance(self.verified_by, Unset):
            verified_by = UNSET
        elif isinstance(self.verified_by, str):
            verified_by = self.verified_by
        elif isinstance(self.verified_by, str):
            verified_by = self.verified_by
        elif isinstance(self.verified_by, str):
            verified_by = self.verified_by
        else:
            verified_by = self.verified_by

        verified_note: None | str | Unset
        if isinstance(self.verified_note, Unset):
            verified_note = UNSET
        else:
            verified_note = self.verified_note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role
        if declared is not UNSET:
            field_dict["declared"] = declared
        if verified_by is not UNSET:
            field_dict["verifiedBy"] = verified_by
        if verified_note is not UNSET:
            field_dict["verifiedNote"] = verified_note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))


        def _parse_declared(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        declared = _parse_declared(d.pop("declared", UNSET))


        def _parse_verified_by(data: object) -> CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_type_1 = check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_1(data)



                return verified_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_type_2_type_1 = check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_2_type_1(data)



                return verified_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_by_type_3_type_1 = check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_3_type_1(data)



                return verified_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1 | CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType3Type1 | None | Unset, data)

        verified_by = _parse_verified_by(d.pop("verifiedBy", UNSET))


        def _parse_verified_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verified_note = _parse_verified_note(d.pop("verifiedNote", UNSET))


        create_data_sq_batch_body_rows_item_transfer_authority_type_0 = cls(
            name=name,
            role=role,
            declared=declared,
            verified_by=verified_by,
            verified_note=verified_note,
        )


        create_data_sq_batch_body_rows_item_transfer_authority_type_0.additional_properties = d
        return create_data_sq_batch_body_rows_item_transfer_authority_type_0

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
