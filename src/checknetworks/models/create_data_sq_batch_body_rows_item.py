from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0





T = TypeVar("T", bound="CreateDataSqBatchBodyRowsItem")



@_attrs_define
class CreateDataSqBatchBodyRowsItem:
    """ One premises. Give `locId` or `address`, not both.

        Attributes:
            loc_id (str | Unset): An NBN Location ID or an Opticomm Property ID. Example: LOC000000000001.
            address (str | Unset): A street address, resolved to its location first. Example: 16 De Vecchi Close, Edmonton
                QLD 4869.
            reference (None | str | Unset): Your reference for the row, given back with its result.
            avc (None | str | Unset): For a transfer, the service in use at the premises, in any case.
            authority_date (datetime.date | None | Unset): For a transfer, the date the end user gave authority.
            transfer_authority (CreateDataSqBatchBodyRowsItemTransferAuthorityType0 | None | Unset): For a transfer, who
                authorised it and how you checked them. It takes the fields of an order's `transferAuthority`. None is required
                here, but a row without all it needs does not become a draft order in the portal's bundles.
     """

    loc_id: str | Unset = UNSET
    address: str | Unset = UNSET
    reference: None | str | Unset = UNSET
    avc: None | str | Unset = UNSET
    authority_date: datetime.date | None | Unset = UNSET
    transfer_authority: CreateDataSqBatchBodyRowsItemTransferAuthorityType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0 # noqa: PLC0415
        loc_id = self.loc_id

        address = self.address

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        avc: None | str | Unset
        if isinstance(self.avc, Unset):
            avc = UNSET
        else:
            avc = self.avc

        authority_date: None | str | Unset
        if isinstance(self.authority_date, Unset):
            authority_date = UNSET
        elif isinstance(self.authority_date, datetime.date):
            authority_date = self.authority_date.isoformat()
        else:
            authority_date = self.authority_date

        transfer_authority: dict[str, Any] | None | Unset
        if isinstance(self.transfer_authority, Unset):
            transfer_authority = UNSET
        elif isinstance(self.transfer_authority, CreateDataSqBatchBodyRowsItemTransferAuthorityType0):
            transfer_authority = self.transfer_authority.to_dict()
        else:
            transfer_authority = self.transfer_authority


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if loc_id is not UNSET:
            field_dict["locId"] = loc_id
        if address is not UNSET:
            field_dict["address"] = address
        if reference is not UNSET:
            field_dict["reference"] = reference
        if avc is not UNSET:
            field_dict["avc"] = avc
        if authority_date is not UNSET:
            field_dict["authorityDate"] = authority_date
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_data_sq_batch_body_rows_item_transfer_authority_type_0 import CreateDataSqBatchBodyRowsItemTransferAuthorityType0 # noqa: PLC0415
        d = dict(src_dict)
        loc_id = d.pop("locId", UNSET)

        address = d.pop("address", UNSET)

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        def _parse_avc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avc = _parse_avc(d.pop("avc", UNSET))


        def _parse_authority_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_date_type_0 = datetime.date.fromisoformat(data)



                return authority_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        authority_date = _parse_authority_date(d.pop("authorityDate", UNSET))


        def _parse_transfer_authority(data: object) -> CreateDataSqBatchBodyRowsItemTransferAuthorityType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                transfer_authority_type_0 = CreateDataSqBatchBodyRowsItemTransferAuthorityType0.from_dict(data)



                return transfer_authority_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateDataSqBatchBodyRowsItemTransferAuthorityType0 | None | Unset, data)

        transfer_authority = _parse_transfer_authority(d.pop("transferAuthority", UNSET))


        create_data_sq_batch_body_rows_item = cls(
            loc_id=loc_id,
            address=address,
            reference=reference,
            avc=avc,
            authority_date=authority_date,
            transfer_authority=transfer_authority,
        )


        create_data_sq_batch_body_rows_item.additional_properties = d
        return create_data_sq_batch_body_rows_item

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
