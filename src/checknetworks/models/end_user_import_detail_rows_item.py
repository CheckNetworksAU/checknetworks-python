from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_import_detail_rows_item_outcome import check_end_user_import_detail_rows_item_outcome
from ..models.end_user_import_detail_rows_item_outcome import EndUserImportDetailRowsItemOutcome
from typing import cast






T = TypeVar("T", bound="EndUserImportDetailRowsItem")



@_attrs_define
class EndUserImportDetailRowsItem:
    """ 
        Attributes:
            row_number (int): The line in the file, or the row's place in `rows` counting from 1.
            outcome (EndUserImportDetailRowsItemOutcome):
            end_user (None | str): The end user made from this row, by number.
            name (None | str):
            email (None | str): The row's email. Null while a family violence safety record withholds the contacts of the
                end user made from it.
            reason (None | str): Why it was skipped or failed, or what went wrong after we made it, such as an invite we
                could not send.
     """

    row_number: int
    outcome: EndUserImportDetailRowsItemOutcome
    end_user: None | str
    name: None | str
    email: None | str
    reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        row_number = self.row_number

        outcome: str = self.outcome

        end_user: None | str
        end_user = self.end_user

        name: None | str
        name = self.name

        email: None | str
        email = self.email

        reason: None | str
        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "rowNumber": row_number,
            "outcome": outcome,
            "endUser": end_user,
            "name": name,
            "email": email,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        row_number = d.pop("rowNumber")

        outcome = check_end_user_import_detail_rows_item_outcome(d.pop("outcome"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        end_user_import_detail_rows_item = cls(
            row_number=row_number,
            outcome=outcome,
            end_user=end_user,
            name=name,
            email=email,
            reason=reason,
        )


        end_user_import_detail_rows_item.additional_properties = d
        return end_user_import_detail_rows_item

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
