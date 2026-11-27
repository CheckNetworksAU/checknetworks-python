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
  from ..models.xero_status_counts import XeroStatusCounts
  from ..models.xero_status_last_error_type_0 import XeroStatusLastErrorType0





T = TypeVar("T", bound="XeroStatus")



@_attrs_define
class XeroStatus:
    """ Your own Xero connection, as Integrations → Xero in the portal shows it: whether it works, what still stops a push,
    and how much is waiting.

        Attributes:
            configured (bool): Xero can be connected here. `false` means connecting is not available at the moment.
            connected (bool): An organisation is connected and Xero still accepts the connection.
            needs_reconnect (bool): Xero no longer accepts the connection. It expired, or you removed it in Xero. We send
                nothing until you connect again in the portal.
            problems (list[str]): What still stops a push, in words. It may be a mapping not chosen yet, or an account or
                tax rate archived in Xero since. Empty when ready. Fix these with Set Xero Mapping. Example: ['Choose the
                default sales account.'].
            counts (XeroStatusCounts): How many end-user ledger entries are in each state.
            organisation (None | str | Unset): The connected Xero organisation's name. Example: Demo Company (AU).
            push_from (datetime.date | None | Unset): We send only documents from this date on. It is the day you connected.
                We take earlier ones to be in your books already. Example: 2026-11-01.
            push_payments (bool | Unset): Whether payments you record are sent too, as well as invoices and credit notes.
            chart_error (None | str | Unset): Why your chart of accounts could not be read from Xero just now, when it could
                not. `problems` is then empty.
            last_push_at (datetime.datetime | None | Unset): When an entry was last sent or tried, by any push. That
                includes the nightly push, the portal's Send Now and this API.
            last_error (None | Unset | XeroStatusLastErrorType0): The newest reason Xero gave for refusing an entry still
                failed or sent in part.
     """

    configured: bool
    connected: bool
    needs_reconnect: bool
    problems: list[str]
    counts: XeroStatusCounts
    organisation: None | str | Unset = UNSET
    push_from: datetime.date | None | Unset = UNSET
    push_payments: bool | Unset = UNSET
    chart_error: None | str | Unset = UNSET
    last_push_at: datetime.datetime | None | Unset = UNSET
    last_error: None | Unset | XeroStatusLastErrorType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.xero_status_counts import XeroStatusCounts # noqa: PLC0415
        from ..models.xero_status_last_error_type_0 import XeroStatusLastErrorType0 # noqa: PLC0415
        configured = self.configured

        connected = self.connected

        needs_reconnect = self.needs_reconnect

        problems = self.problems



        counts = self.counts.to_dict()

        organisation: None | str | Unset
        if isinstance(self.organisation, Unset):
            organisation = UNSET
        else:
            organisation = self.organisation

        push_from: None | str | Unset
        if isinstance(self.push_from, Unset):
            push_from = UNSET
        elif isinstance(self.push_from, datetime.date):
            push_from = self.push_from.isoformat()
        else:
            push_from = self.push_from

        push_payments = self.push_payments

        chart_error: None | str | Unset
        if isinstance(self.chart_error, Unset):
            chart_error = UNSET
        else:
            chart_error = self.chart_error

        last_push_at: None | str | Unset
        if isinstance(self.last_push_at, Unset):
            last_push_at = UNSET
        elif isinstance(self.last_push_at, datetime.datetime):
            last_push_at = self.last_push_at.isoformat()
        else:
            last_push_at = self.last_push_at

        last_error: dict[str, Any] | None | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        elif isinstance(self.last_error, XeroStatusLastErrorType0):
            last_error = self.last_error.to_dict()
        else:
            last_error = self.last_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "configured": configured,
            "connected": connected,
            "needsReconnect": needs_reconnect,
            "problems": problems,
            "counts": counts,
        })
        if organisation is not UNSET:
            field_dict["organisation"] = organisation
        if push_from is not UNSET:
            field_dict["pushFrom"] = push_from
        if push_payments is not UNSET:
            field_dict["pushPayments"] = push_payments
        if chart_error is not UNSET:
            field_dict["chartError"] = chart_error
        if last_push_at is not UNSET:
            field_dict["lastPushAt"] = last_push_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.xero_status_counts import XeroStatusCounts # noqa: PLC0415
        from ..models.xero_status_last_error_type_0 import XeroStatusLastErrorType0 # noqa: PLC0415
        d = dict(src_dict)
        configured = d.pop("configured")

        connected = d.pop("connected")

        needs_reconnect = d.pop("needsReconnect")

        problems = cast(list[str], d.pop("problems"))


        counts = XeroStatusCounts.from_dict(d.pop("counts"))




        def _parse_organisation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        organisation = _parse_organisation(d.pop("organisation", UNSET))


        def _parse_push_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                push_from_type_0 = datetime.date.fromisoformat(data)



                return push_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        push_from = _parse_push_from(d.pop("pushFrom", UNSET))


        push_payments = d.pop("pushPayments", UNSET)

        def _parse_chart_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chart_error = _parse_chart_error(d.pop("chartError", UNSET))


        def _parse_last_push_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_push_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_push_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_push_at = _parse_last_push_at(d.pop("lastPushAt", UNSET))


        def _parse_last_error(data: object) -> None | Unset | XeroStatusLastErrorType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_error_type_0 = XeroStatusLastErrorType0.from_dict(data)



                return last_error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | XeroStatusLastErrorType0, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        xero_status = cls(
            configured=configured,
            connected=connected,
            needs_reconnect=needs_reconnect,
            problems=problems,
            counts=counts,
            organisation=organisation,
            push_from=push_from,
            push_payments=push_payments,
            chart_error=chart_error,
            last_push_at=last_push_at,
            last_error=last_error,
        )


        xero_status.additional_properties = d
        return xero_status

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
