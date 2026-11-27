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
  from ..models.check_end_user_final_invoice_response_200_result_final_invoice_reasons_item import CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem





T = TypeVar("T", bound="CheckEndUserFinalInvoiceResponse200Result")



@_attrs_define
class CheckEndUserFinalInvoiceResponse200Result:
    """ 
        Attributes:
            end_user (str | Unset):
            final_invoice_allowed (bool | Unset):
            final_invoice_earliest_date (datetime.date | None | Unset):
            final_invoice_reasons (list[CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem] | Unset):
     """

    end_user: str | Unset = UNSET
    final_invoice_allowed: bool | Unset = UNSET
    final_invoice_earliest_date: datetime.date | None | Unset = UNSET
    final_invoice_reasons: list[CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_end_user_final_invoice_response_200_result_final_invoice_reasons_item import CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem # noqa: PLC0415
        end_user = self.end_user

        final_invoice_allowed = self.final_invoice_allowed

        final_invoice_earliest_date: None | str | Unset
        if isinstance(self.final_invoice_earliest_date, Unset):
            final_invoice_earliest_date = UNSET
        elif isinstance(self.final_invoice_earliest_date, datetime.date):
            final_invoice_earliest_date = self.final_invoice_earliest_date.isoformat()
        else:
            final_invoice_earliest_date = self.final_invoice_earliest_date

        final_invoice_reasons: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.final_invoice_reasons, Unset):
            final_invoice_reasons = []
            for final_invoice_reasons_item_data in self.final_invoice_reasons:
                final_invoice_reasons_item = final_invoice_reasons_item_data.to_dict()
                final_invoice_reasons.append(final_invoice_reasons_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if final_invoice_allowed is not UNSET:
            field_dict["finalInvoiceAllowed"] = final_invoice_allowed
        if final_invoice_earliest_date is not UNSET:
            field_dict["finalInvoiceEarliestDate"] = final_invoice_earliest_date
        if final_invoice_reasons is not UNSET:
            field_dict["finalInvoiceReasons"] = final_invoice_reasons

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_end_user_final_invoice_response_200_result_final_invoice_reasons_item import CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem # noqa: PLC0415
        d = dict(src_dict)
        end_user = d.pop("endUser", UNSET)

        final_invoice_allowed = d.pop("finalInvoiceAllowed", UNSET)

        def _parse_final_invoice_earliest_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                final_invoice_earliest_date_type_0 = datetime.date.fromisoformat(data)



                return final_invoice_earliest_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        final_invoice_earliest_date = _parse_final_invoice_earliest_date(d.pop("finalInvoiceEarliestDate", UNSET))


        _final_invoice_reasons = d.pop("finalInvoiceReasons", UNSET)
        final_invoice_reasons: list[CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem] | Unset = UNSET
        if _final_invoice_reasons is not UNSET:
            final_invoice_reasons = []
            for final_invoice_reasons_item_data in _final_invoice_reasons:
                final_invoice_reasons_item = CheckEndUserFinalInvoiceResponse200ResultFinalInvoiceReasonsItem.from_dict(final_invoice_reasons_item_data)



                final_invoice_reasons.append(final_invoice_reasons_item)


        check_end_user_final_invoice_response_200_result = cls(
            end_user=end_user,
            final_invoice_allowed=final_invoice_allowed,
            final_invoice_earliest_date=final_invoice_earliest_date,
            final_invoice_reasons=final_invoice_reasons,
        )


        check_end_user_final_invoice_response_200_result.additional_properties = d
        return check_end_user_final_invoice_response_200_result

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
