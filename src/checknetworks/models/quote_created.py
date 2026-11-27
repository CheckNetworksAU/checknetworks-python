from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quote_created_status import check_quote_created_status
from ..models.quote_created_status import QuoteCreatedStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="QuoteCreated")



@_attrs_define
class QuoteCreated:
    """ 
        Attributes:
            id (str | Unset): A unique identifier for quote
            status (QuoteCreatedStatus | Unset): Status of the Quote being requested. Example: Acknowledged.
            external_id (str | Unset): Reference provided by the RSP
     """

    id: str | Unset = UNSET
    status: QuoteCreatedStatus | Unset = UNSET
    external_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        external_id = self.external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _status = d.pop("status", UNSET)
        status: QuoteCreatedStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_quote_created_status(_status)




        external_id = d.pop("externalId", UNSET)

        quote_created = cls(
            id=id,
            status=status,
            external_id=external_id,
        )


        quote_created.additional_properties = d
        return quote_created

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
