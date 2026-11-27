from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_dispute_status import check_end_user_dispute_status
from ..models.end_user_dispute_status import EndUserDisputeStatus
from ..models.end_user_dispute_type import check_end_user_dispute_type
from ..models.end_user_dispute_type import EndUserDisputeType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_dispute_resolution import EndUserDisputeResolution





T = TypeVar("T", bound="EndUserDispute")



@_attrs_define
class EndUserDispute:
    """ An end user's dispute of a charge on an invoice you issued them. While it is open the disputed amount is not
    collected.

        Attributes:
            id (UUID): The dispute's public id, as `/end-users/disputes/{id}` takes it.
            type_ (EndUserDisputeType):
            end_user (str):
            invoice_id (str):
            status (EndUserDisputeStatus):
            amount_disputed (str):  Example: 12.50.
            resolution (EndUserDisputeResolution):
            end_user_name (None | str | Unset):
            invoice_number (None | str | Unset):
            invoice_line_id (None | Unset | UUID): The line disputed, by its public id, or null for the bill as a whole.
            currency (str | Unset):  Example: AUD.
            raised_by (None | str | Unset): Who raised it, by kind. An example is the end user's own portal login.
            notes (None | str | Unset): What the end user said.
            raised_at (datetime.datetime | None | Unset):
     """

    id: UUID
    type_: EndUserDisputeType
    end_user: str
    invoice_id: str
    status: EndUserDisputeStatus
    amount_disputed: str
    resolution: EndUserDisputeResolution
    end_user_name: None | str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    invoice_line_id: None | Unset | UUID = UNSET
    currency: str | Unset = UNSET
    raised_by: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    raised_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_dispute_resolution import EndUserDisputeResolution # noqa: PLC0415
        id = str(self.id)

        type_: str = self.type_

        end_user = self.end_user

        invoice_id = self.invoice_id

        status: str = self.status

        amount_disputed = self.amount_disputed

        resolution = self.resolution.to_dict()

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        invoice_line_id: None | str | Unset
        if isinstance(self.invoice_line_id, Unset):
            invoice_line_id = UNSET
        elif isinstance(self.invoice_line_id, UUID):
            invoice_line_id = str(self.invoice_line_id)
        else:
            invoice_line_id = self.invoice_line_id

        currency = self.currency

        raised_by: None | str | Unset
        if isinstance(self.raised_by, Unset):
            raised_by = UNSET
        else:
            raised_by = self.raised_by

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        raised_at: None | str | Unset
        if isinstance(self.raised_at, Unset):
            raised_at = UNSET
        elif isinstance(self.raised_at, datetime.datetime):
            raised_at = self.raised_at.isoformat()
        else:
            raised_at = self.raised_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "endUser": end_user,
            "invoiceId": invoice_id,
            "status": status,
            "amountDisputed": amount_disputed,
            "resolution": resolution,
        })
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if invoice_line_id is not UNSET:
            field_dict["invoiceLineId"] = invoice_line_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if raised_by is not UNSET:
            field_dict["raisedBy"] = raised_by
        if notes is not UNSET:
            field_dict["notes"] = notes
        if raised_at is not UNSET:
            field_dict["raisedAt"] = raised_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_dispute_resolution import EndUserDisputeResolution # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_end_user_dispute_type(d.pop("type"))




        end_user = d.pop("endUser")

        invoice_id = d.pop("invoiceId")

        status = check_end_user_dispute_status(d.pop("status"))




        amount_disputed = d.pop("amountDisputed")

        resolution = EndUserDisputeResolution.from_dict(d.pop("resolution"))




        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        def _parse_invoice_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_line_id_type_0 = UUID(data)



                return invoice_line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        invoice_line_id = _parse_invoice_line_id(d.pop("invoiceLineId", UNSET))


        currency = d.pop("currency", UNSET)

        def _parse_raised_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raised_by = _parse_raised_by(d.pop("raisedBy", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_raised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                raised_at_type_0 = datetime.datetime.fromisoformat(data)



                return raised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        raised_at = _parse_raised_at(d.pop("raisedAt", UNSET))


        end_user_dispute = cls(
            id=id,
            type_=type_,
            end_user=end_user,
            invoice_id=invoice_id,
            status=status,
            amount_disputed=amount_disputed,
            resolution=resolution,
            end_user_name=end_user_name,
            invoice_number=invoice_number,
            invoice_line_id=invoice_line_id,
            currency=currency,
            raised_by=raised_by,
            notes=notes,
            raised_at=raised_at,
        )


        end_user_dispute.additional_properties = d
        return end_user_dispute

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
