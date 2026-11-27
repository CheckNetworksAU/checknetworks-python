from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_end_user_final_invoice_response_200_result_code import check_issue_end_user_final_invoice_response_200_result_code
from ..models.issue_end_user_final_invoice_response_200_result_code import IssueEndUserFinalInvoiceResponse200ResultCode
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="IssueEndUserFinalInvoiceResponse200Result")



@_attrs_define
class IssueEndUserFinalInvoiceResponse200Result:
    """ 
        Attributes:
            end_user (str | Unset):
            finally_invoiced_through (datetime.date | None | Unset): The last service's end date, the day they are finally
                invoiced through.
            code (IssueEndUserFinalInvoiceResponse200ResultCode | Unset):
            message (str | Unset):
     """

    end_user: str | Unset = UNSET
    finally_invoiced_through: datetime.date | None | Unset = UNSET
    code: IssueEndUserFinalInvoiceResponse200ResultCode | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        finally_invoiced_through: None | str | Unset
        if isinstance(self.finally_invoiced_through, Unset):
            finally_invoiced_through = UNSET
        elif isinstance(self.finally_invoiced_through, datetime.date):
            finally_invoiced_through = self.finally_invoiced_through.isoformat()
        else:
            finally_invoiced_through = self.finally_invoiced_through

        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code


        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if finally_invoiced_through is not UNSET:
            field_dict["finallyInvoicedThrough"] = finally_invoiced_through
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user = d.pop("endUser", UNSET)

        def _parse_finally_invoiced_through(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finally_invoiced_through_type_0 = datetime.date.fromisoformat(data)



                return finally_invoiced_through_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        finally_invoiced_through = _parse_finally_invoiced_through(d.pop("finallyInvoicedThrough", UNSET))


        _code = d.pop("code", UNSET)
        code: IssueEndUserFinalInvoiceResponse200ResultCode | Unset
        if isinstance(_code,  Unset):
            code = UNSET
        else:
            code = check_issue_end_user_final_invoice_response_200_result_code(_code)




        message = d.pop("message", UNSET)

        issue_end_user_final_invoice_response_200_result = cls(
            end_user=end_user,
            finally_invoiced_through=finally_invoiced_through,
            code=code,
            message=message,
        )


        issue_end_user_final_invoice_response_200_result.additional_properties = d
        return issue_end_user_final_invoice_response_200_result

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
