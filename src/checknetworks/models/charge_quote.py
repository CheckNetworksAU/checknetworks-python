from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.charge_quote_kind import ChargeQuoteKind
from ..models.charge_quote_kind import check_charge_quote_kind
from ..models.charge_quote_responded_via_type_1 import ChargeQuoteRespondedViaType1
from ..models.charge_quote_responded_via_type_1 import check_charge_quote_responded_via_type_1
from ..models.charge_quote_responded_via_type_2_type_1 import ChargeQuoteRespondedViaType2Type1
from ..models.charge_quote_responded_via_type_2_type_1 import check_charge_quote_responded_via_type_2_type_1
from ..models.charge_quote_responded_via_type_3_type_1 import ChargeQuoteRespondedViaType3Type1
from ..models.charge_quote_responded_via_type_3_type_1 import check_charge_quote_responded_via_type_3_type_1
from ..models.charge_quote_state import ChargeQuoteState
from ..models.charge_quote_state import check_charge_quote_state
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ChargeQuote")



@_attrs_define
class ChargeQuote:
    """ A price our staff quoted on a ticket for colocation remote hands or an extra. Accept it and we go ahead; we bill no
    more than the amount you accepted. A remote-hands request sent with `acceptCharge: true` carries one already
    accepted, at your listed rate.

        Attributes:
            id (UUID): The quote's id, as the accept and decline calls take it. Example:
                5c6d7e8f-9a0b-4c1d-8e2f-3a4b5c6d7e8f.
            ticket (str): The reference of the ticket it is on. Example: INC-7K3F9Q.
            kind (ChargeQuoteKind): Remote hands, or a colocation extra such as a power outlet or cross-connect.
            description (str): What the charge is for. Example: Swap the failed power supply in U12.
            amount_ex_gst (str): The amount quoted, in dollars, ex GST. Example: 250.00.
            currency (str):  Example: AUD.
            state (ChargeQuoteState): `offered` waits for your answer. `accepted` and `declined` are your answer.
                `withdrawn` means our staff took the quote back before you answered.
            offered_at (datetime.datetime):
            responded_at (datetime.datetime | None): When the quote was accepted or declined. Null until then.
            responded_via (ChargeQuoteRespondedViaType1 | ChargeQuoteRespondedViaType2Type1 |
                ChargeQuoteRespondedViaType3Type1 | None): Where it was answered: `portal` on the portal's ticket page,
                `request_form` on the portal's remote-hands request, or `api` by this API, including a remote-hands request sent
                with `acceptCharge`. Null until answered.
            withdrawn_at (datetime.datetime | None): When our staff withdrew it. Null unless `withdrawn`.
     """

    id: UUID
    ticket: str
    kind: ChargeQuoteKind
    description: str
    amount_ex_gst: str
    currency: str
    state: ChargeQuoteState
    offered_at: datetime.datetime
    responded_at: datetime.datetime | None
    responded_via: ChargeQuoteRespondedViaType1 | ChargeQuoteRespondedViaType2Type1 | ChargeQuoteRespondedViaType3Type1 | None
    withdrawn_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        ticket = self.ticket

        kind: str = self.kind

        description = self.description

        amount_ex_gst = self.amount_ex_gst

        currency = self.currency

        state: str = self.state

        offered_at = self.offered_at.isoformat()

        responded_at: None | str
        if isinstance(self.responded_at, datetime.datetime):
            responded_at = self.responded_at.isoformat()
        else:
            responded_at = self.responded_at

        responded_via: None | str
        if isinstance(self.responded_via, str):
            responded_via = self.responded_via
        elif isinstance(self.responded_via, str):
            responded_via = self.responded_via
        elif isinstance(self.responded_via, str):
            responded_via = self.responded_via
        else:
            responded_via = self.responded_via

        withdrawn_at: None | str
        if isinstance(self.withdrawn_at, datetime.datetime):
            withdrawn_at = self.withdrawn_at.isoformat()
        else:
            withdrawn_at = self.withdrawn_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "ticket": ticket,
            "kind": kind,
            "description": description,
            "amountExGst": amount_ex_gst,
            "currency": currency,
            "state": state,
            "offeredAt": offered_at,
            "respondedAt": responded_at,
            "respondedVia": responded_via,
            "withdrawnAt": withdrawn_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        ticket = d.pop("ticket")

        kind = check_charge_quote_kind(d.pop("kind"))




        description = d.pop("description")

        amount_ex_gst = d.pop("amountExGst")

        currency = d.pop("currency")

        state = check_charge_quote_state(d.pop("state"))




        offered_at = datetime.datetime.fromisoformat(d.pop("offeredAt"))




        def _parse_responded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responded_at_type_0 = datetime.datetime.fromisoformat(data)



                return responded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        responded_at = _parse_responded_at(d.pop("respondedAt"))


        def _parse_responded_via(data: object) -> ChargeQuoteRespondedViaType1 | ChargeQuoteRespondedViaType2Type1 | ChargeQuoteRespondedViaType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responded_via_type_1 = check_charge_quote_responded_via_type_1(data)



                return responded_via_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responded_via_type_2_type_1 = check_charge_quote_responded_via_type_2_type_1(data)



                return responded_via_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responded_via_type_3_type_1 = check_charge_quote_responded_via_type_3_type_1(data)



                return responded_via_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChargeQuoteRespondedViaType1 | ChargeQuoteRespondedViaType2Type1 | ChargeQuoteRespondedViaType3Type1 | None, data)

        responded_via = _parse_responded_via(d.pop("respondedVia"))


        def _parse_withdrawn_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawn_at_type_0 = datetime.datetime.fromisoformat(data)



                return withdrawn_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawnAt"))


        charge_quote = cls(
            id=id,
            ticket=ticket,
            kind=kind,
            description=description,
            amount_ex_gst=amount_ex_gst,
            currency=currency,
            state=state,
            offered_at=offered_at,
            responded_at=responded_at,
            responded_via=responded_via,
            withdrawn_at=withdrawn_at,
        )


        charge_quote.additional_properties = d
        return charge_quote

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
