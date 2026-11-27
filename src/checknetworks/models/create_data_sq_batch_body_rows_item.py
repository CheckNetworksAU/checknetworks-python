from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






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
     """

    loc_id: str | Unset = UNSET
    address: str | Unset = UNSET
    reference: None | str | Unset = UNSET
    avc: None | str | Unset = UNSET
    authority_date: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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


        create_data_sq_batch_body_rows_item = cls(
            loc_id=loc_id,
            address=address,
            reference=reference,
            avc=avc,
            authority_date=authority_date,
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
