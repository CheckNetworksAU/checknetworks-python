from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_line_detail_row_kind import BillingLineDetailRowKind
from ..models.billing_line_detail_row_kind import check_billing_line_detail_row_kind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="BillingLineDetailRow")



@_attrs_define
class BillingLineDetailRow:
    """ One row behind an invoice line. `kind` says which fields it has. A `call` is one of the calls a usage line charges.
    A `burst_settlement` is the 95th percentile behind a transit burst line.

        Attributes:
            kind (BillingLineDetailRowKind):
            start_at (datetime.datetime | None | Unset): When the call started (`call`).
            dialled (None | str | Unset): The number dialled, E.164 without the `+` (`call`). Example: 61298765432.
            duration_seconds (int | Unset): The call's length in seconds (`call`).
            included (bool | Unset): The call was inside an included allowance, so it charged nothing (`call`).
            charge_ex_gst (str | Unset): The call's charge without GST, to 4 decimal places as rated (`call`). Example:
                0.1250.
            period_start (None | str | Unset): The settlement's first day (`burst_settlement`).
            period_end (None | str | Unset): The settlement's last day (`burst_settlement`).
            p_95_in_mbps (float | None | Unset):
            p_95_out_mbps (float | None | Unset):
            commit_mbps (float | None | Unset):
            overage_mbps (float | None | Unset):
            billed_mbps (float | None | Unset): The whole Mbps above the commit that was billed.
     """

    kind: BillingLineDetailRowKind
    start_at: datetime.datetime | None | Unset = UNSET
    dialled: None | str | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    included: bool | Unset = UNSET
    charge_ex_gst: str | Unset = UNSET
    period_start: None | str | Unset = UNSET
    period_end: None | str | Unset = UNSET
    p_95_in_mbps: float | None | Unset = UNSET
    p_95_out_mbps: float | None | Unset = UNSET
    commit_mbps: float | None | Unset = UNSET
    overage_mbps: float | None | Unset = UNSET
    billed_mbps: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        start_at: None | str | Unset
        if isinstance(self.start_at, Unset):
            start_at = UNSET
        elif isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        dialled: None | str | Unset
        if isinstance(self.dialled, Unset):
            dialled = UNSET
        else:
            dialled = self.dialled

        duration_seconds = self.duration_seconds

        included = self.included

        charge_ex_gst = self.charge_ex_gst

        period_start: None | str | Unset
        if isinstance(self.period_start, Unset):
            period_start = UNSET
        else:
            period_start = self.period_start

        period_end: None | str | Unset
        if isinstance(self.period_end, Unset):
            period_end = UNSET
        else:
            period_end = self.period_end

        p_95_in_mbps: float | None | Unset
        if isinstance(self.p_95_in_mbps, Unset):
            p_95_in_mbps = UNSET
        else:
            p_95_in_mbps = self.p_95_in_mbps

        p_95_out_mbps: float | None | Unset
        if isinstance(self.p_95_out_mbps, Unset):
            p_95_out_mbps = UNSET
        else:
            p_95_out_mbps = self.p_95_out_mbps

        commit_mbps: float | None | Unset
        if isinstance(self.commit_mbps, Unset):
            commit_mbps = UNSET
        else:
            commit_mbps = self.commit_mbps

        overage_mbps: float | None | Unset
        if isinstance(self.overage_mbps, Unset):
            overage_mbps = UNSET
        else:
            overage_mbps = self.overage_mbps

        billed_mbps: float | None | Unset
        if isinstance(self.billed_mbps, Unset):
            billed_mbps = UNSET
        else:
            billed_mbps = self.billed_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
        })
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if dialled is not UNSET:
            field_dict["dialled"] = dialled
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if included is not UNSET:
            field_dict["included"] = included
        if charge_ex_gst is not UNSET:
            field_dict["chargeExGst"] = charge_ex_gst
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if p_95_in_mbps is not UNSET:
            field_dict["p95InMbps"] = p_95_in_mbps
        if p_95_out_mbps is not UNSET:
            field_dict["p95OutMbps"] = p_95_out_mbps
        if commit_mbps is not UNSET:
            field_dict["commitMbps"] = commit_mbps
        if overage_mbps is not UNSET:
            field_dict["overageMbps"] = overage_mbps
        if billed_mbps is not UNSET:
            field_dict["billedMbps"] = billed_mbps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_billing_line_detail_row_kind(d.pop("kind"))




        def _parse_start_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_at = _parse_start_at(d.pop("startAt", UNSET))


        def _parse_dialled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dialled = _parse_dialled(d.pop("dialled", UNSET))


        duration_seconds = d.pop("durationSeconds", UNSET)

        included = d.pop("included", UNSET)

        charge_ex_gst = d.pop("chargeExGst", UNSET)

        def _parse_period_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period_start = _parse_period_start(d.pop("periodStart", UNSET))


        def _parse_period_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period_end = _parse_period_end(d.pop("periodEnd", UNSET))


        def _parse_p_95_in_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        p_95_in_mbps = _parse_p_95_in_mbps(d.pop("p95InMbps", UNSET))


        def _parse_p_95_out_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        p_95_out_mbps = _parse_p_95_out_mbps(d.pop("p95OutMbps", UNSET))


        def _parse_commit_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        commit_mbps = _parse_commit_mbps(d.pop("commitMbps", UNSET))


        def _parse_overage_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        overage_mbps = _parse_overage_mbps(d.pop("overageMbps", UNSET))


        def _parse_billed_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        billed_mbps = _parse_billed_mbps(d.pop("billedMbps", UNSET))


        billing_line_detail_row = cls(
            kind=kind,
            start_at=start_at,
            dialled=dialled,
            duration_seconds=duration_seconds,
            included=included,
            charge_ex_gst=charge_ex_gst,
            period_start=period_start,
            period_end=period_end,
            p_95_in_mbps=p_95_in_mbps,
            p_95_out_mbps=p_95_out_mbps,
            commit_mbps=commit_mbps,
            overage_mbps=overage_mbps,
            billed_mbps=billed_mbps,
        )


        billing_line_detail_row.additional_properties = d
        return billing_line_detail_row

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
