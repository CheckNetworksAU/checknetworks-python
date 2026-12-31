from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.dfv_statement_commitments_item_key import check_dfv_statement_commitments_item_key
from ..models.dfv_statement_commitments_item_key import DfvStatementCommitmentsItemKey
from typing import cast
import datetime






T = TypeVar("T", bound="DfvStatementCommitmentsItem")



@_attrs_define
class DfvStatementCommitmentsItem:
    """ 
        Attributes:
            key (DfvStatementCommitmentsItemKey):
            text (str): What your family violence page says once this is confirmed.
            confirmed (bool):
            confirmed_by (None | str): The name of the user who confirmed it.
            confirmed_at (datetime.datetime | None):
     """

    key: DfvStatementCommitmentsItemKey
    text: str
    confirmed: bool
    confirmed_by: None | str
    confirmed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key: str = self.key

        text = self.text

        confirmed = self.confirmed

        confirmed_by: None | str
        confirmed_by = self.confirmed_by

        confirmed_at: None | str
        if isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "text": text,
            "confirmed": confirmed,
            "confirmedBy": confirmed_by,
            "confirmedAt": confirmed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = check_dfv_statement_commitments_item_key(d.pop("key"))




        text = d.pop("text")

        confirmed = d.pop("confirmed")

        def _parse_confirmed_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        confirmed_by = _parse_confirmed_by(d.pop("confirmedBy"))


        def _parse_confirmed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt"))


        dfv_statement_commitments_item = cls(
            key=key,
            text=text,
            confirmed=confirmed,
            confirmed_by=confirmed_by,
            confirmed_at=confirmed_at,
        )


        dfv_statement_commitments_item.additional_properties = d
        return dfv_statement_commitments_item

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
