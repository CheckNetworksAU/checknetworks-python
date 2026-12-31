from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_deposit_amount_corrections_item_corrected_via import check_end_user_deposit_amount_corrections_item_corrected_via
from ..models.end_user_deposit_amount_corrections_item_corrected_via import EndUserDepositAmountCorrectionsItemCorrectedVia
from typing import cast
import datetime






T = TypeVar("T", bound="EndUserDepositAmountCorrectionsItem")



@_attrs_define
class EndUserDepositAmountCorrectionsItem:
    """ 
        Attributes:
            from_ (str):  Example: 2000.00.
            to (str):  Example: 200.00.
            reason (str):  Example: Typed an extra zero.
            corrected_at (datetime.datetime):
            corrected_via (EndUserDepositAmountCorrectionsItemCorrectedVia):
            corrected_by (None | str): The login that corrected it. Null for the API, or once that login is removed.
     """

    from_: str
    to: str
    reason: str
    corrected_at: datetime.datetime
    corrected_via: EndUserDepositAmountCorrectionsItemCorrectedVia
    corrected_by: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        reason = self.reason

        corrected_at = self.corrected_at.isoformat()

        corrected_via: str = self.corrected_via

        corrected_by: None | str
        corrected_by = self.corrected_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "to": to,
            "reason": reason,
            "correctedAt": corrected_at,
            "correctedVia": corrected_via,
            "correctedBy": corrected_by,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        reason = d.pop("reason")

        corrected_at = datetime.datetime.fromisoformat(d.pop("correctedAt"))




        corrected_via = check_end_user_deposit_amount_corrections_item_corrected_via(d.pop("correctedVia"))




        def _parse_corrected_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        corrected_by = _parse_corrected_by(d.pop("correctedBy"))


        end_user_deposit_amount_corrections_item = cls(
            from_=from_,
            to=to,
            reason=reason,
            corrected_at=corrected_at,
            corrected_via=corrected_via,
            corrected_by=corrected_by,
        )


        end_user_deposit_amount_corrections_item.additional_properties = d
        return end_user_deposit_amount_corrections_item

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
