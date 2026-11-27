from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.partner_commission_run_status import check_partner_commission_run_status
from ..models.partner_commission_run_status import PartnerCommissionRunStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.get_partner_commission_run_response_200_result_breakdown_item import GetPartnerCommissionRunResponse200ResultBreakdownItem
  from ..models.partner_commission_clawback import PartnerCommissionClawback





T = TypeVar("T", bound="GetPartnerCommissionRunResponse200Result")



@_attrs_define
class GetPartnerCommissionRunResponse200Result:
    """ 
        Attributes:
            id (UUID | Unset): The run's public id, for `GET /partners/commission-runs/{runId}`.
            partner_id (None | str | Unset): The partner's user id, as on GET /account/users.
            partner_name (None | str | Unset):
            month (None | str | Unset):  Example: 2026-10.
            period_start (datetime.date | None | Unset):
            period_end (datetime.date | None | Unset):
            status (PartnerCommissionRunStatus | Unset):
            basis (None | str | Unset): What the rate was applied to.
            revenue_ex_gst (str | Unset):
            revenue_gst (str | Unset):
            revenue_inc_gst (str | Unset):
            commission_ex_gst (str | Unset):
            commission_gst (str | Unset):
            commission_inc_gst (str | Unset):
            clawback_ex_gst (str | Unset): Clawbacks taken off this run.
            clawback_gst (str | Unset):
            clawback_inc_gst (str | Unset):
            payable_ex_gst (str | Unset): Commission less clawbacks, what the partner is paid.
            payable_gst (str | Unset):
            payable_inc_gst (str | Unset):
            currency (str | Unset):  Example: AUD.
            finalised_at (datetime.datetime | None | Unset):
            paid_on (datetime.date | None | Unset):
            paid_reference (None | str | Unset):
            gst_shown (bool | Unset):
            breakdown (list[GetPartnerCommissionRunResponse200ResultBreakdownItem] | Unset):
            clawbacks_taken (list[PartnerCommissionClawback] | Unset):
     """

    id: UUID | Unset = UNSET
    partner_id: None | str | Unset = UNSET
    partner_name: None | str | Unset = UNSET
    month: None | str | Unset = UNSET
    period_start: datetime.date | None | Unset = UNSET
    period_end: datetime.date | None | Unset = UNSET
    status: PartnerCommissionRunStatus | Unset = UNSET
    basis: None | str | Unset = UNSET
    revenue_ex_gst: str | Unset = UNSET
    revenue_gst: str | Unset = UNSET
    revenue_inc_gst: str | Unset = UNSET
    commission_ex_gst: str | Unset = UNSET
    commission_gst: str | Unset = UNSET
    commission_inc_gst: str | Unset = UNSET
    clawback_ex_gst: str | Unset = UNSET
    clawback_gst: str | Unset = UNSET
    clawback_inc_gst: str | Unset = UNSET
    payable_ex_gst: str | Unset = UNSET
    payable_gst: str | Unset = UNSET
    payable_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    finalised_at: datetime.datetime | None | Unset = UNSET
    paid_on: datetime.date | None | Unset = UNSET
    paid_reference: None | str | Unset = UNSET
    gst_shown: bool | Unset = UNSET
    breakdown: list[GetPartnerCommissionRunResponse200ResultBreakdownItem] | Unset = UNSET
    clawbacks_taken: list[PartnerCommissionClawback] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_partner_commission_run_response_200_result_breakdown_item import GetPartnerCommissionRunResponse200ResultBreakdownItem # noqa: PLC0415
        from ..models.partner_commission_clawback import PartnerCommissionClawback # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        partner_id: None | str | Unset
        if isinstance(self.partner_id, Unset):
            partner_id = UNSET
        else:
            partner_id = self.partner_id

        partner_name: None | str | Unset
        if isinstance(self.partner_name, Unset):
            partner_name = UNSET
        else:
            partner_name = self.partner_name

        month: None | str | Unset
        if isinstance(self.month, Unset):
            month = UNSET
        else:
            month = self.month

        period_start: None | str | Unset
        if isinstance(self.period_start, Unset):
            period_start = UNSET
        elif isinstance(self.period_start, datetime.date):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str | Unset
        if isinstance(self.period_end, Unset):
            period_end = UNSET
        elif isinstance(self.period_end, datetime.date):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        basis: None | str | Unset
        if isinstance(self.basis, Unset):
            basis = UNSET
        else:
            basis = self.basis

        revenue_ex_gst = self.revenue_ex_gst

        revenue_gst = self.revenue_gst

        revenue_inc_gst = self.revenue_inc_gst

        commission_ex_gst = self.commission_ex_gst

        commission_gst = self.commission_gst

        commission_inc_gst = self.commission_inc_gst

        clawback_ex_gst = self.clawback_ex_gst

        clawback_gst = self.clawback_gst

        clawback_inc_gst = self.clawback_inc_gst

        payable_ex_gst = self.payable_ex_gst

        payable_gst = self.payable_gst

        payable_inc_gst = self.payable_inc_gst

        currency = self.currency

        finalised_at: None | str | Unset
        if isinstance(self.finalised_at, Unset):
            finalised_at = UNSET
        elif isinstance(self.finalised_at, datetime.datetime):
            finalised_at = self.finalised_at.isoformat()
        else:
            finalised_at = self.finalised_at

        paid_on: None | str | Unset
        if isinstance(self.paid_on, Unset):
            paid_on = UNSET
        elif isinstance(self.paid_on, datetime.date):
            paid_on = self.paid_on.isoformat()
        else:
            paid_on = self.paid_on

        paid_reference: None | str | Unset
        if isinstance(self.paid_reference, Unset):
            paid_reference = UNSET
        else:
            paid_reference = self.paid_reference

        gst_shown = self.gst_shown

        breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = []
            for breakdown_item_data in self.breakdown:
                breakdown_item = breakdown_item_data.to_dict()
                breakdown.append(breakdown_item)



        clawbacks_taken: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.clawbacks_taken, Unset):
            clawbacks_taken = []
            for clawbacks_taken_item_data in self.clawbacks_taken:
                clawbacks_taken_item = clawbacks_taken_item_data.to_dict()
                clawbacks_taken.append(clawbacks_taken_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if month is not UNSET:
            field_dict["month"] = month
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if status is not UNSET:
            field_dict["status"] = status
        if basis is not UNSET:
            field_dict["basis"] = basis
        if revenue_ex_gst is not UNSET:
            field_dict["revenueExGst"] = revenue_ex_gst
        if revenue_gst is not UNSET:
            field_dict["revenueGst"] = revenue_gst
        if revenue_inc_gst is not UNSET:
            field_dict["revenueIncGst"] = revenue_inc_gst
        if commission_ex_gst is not UNSET:
            field_dict["commissionExGst"] = commission_ex_gst
        if commission_gst is not UNSET:
            field_dict["commissionGst"] = commission_gst
        if commission_inc_gst is not UNSET:
            field_dict["commissionIncGst"] = commission_inc_gst
        if clawback_ex_gst is not UNSET:
            field_dict["clawbackExGst"] = clawback_ex_gst
        if clawback_gst is not UNSET:
            field_dict["clawbackGst"] = clawback_gst
        if clawback_inc_gst is not UNSET:
            field_dict["clawbackIncGst"] = clawback_inc_gst
        if payable_ex_gst is not UNSET:
            field_dict["payableExGst"] = payable_ex_gst
        if payable_gst is not UNSET:
            field_dict["payableGst"] = payable_gst
        if payable_inc_gst is not UNSET:
            field_dict["payableIncGst"] = payable_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if finalised_at is not UNSET:
            field_dict["finalisedAt"] = finalised_at
        if paid_on is not UNSET:
            field_dict["paidOn"] = paid_on
        if paid_reference is not UNSET:
            field_dict["paidReference"] = paid_reference
        if gst_shown is not UNSET:
            field_dict["gstShown"] = gst_shown
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if clawbacks_taken is not UNSET:
            field_dict["clawbacksTaken"] = clawbacks_taken

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_partner_commission_run_response_200_result_breakdown_item import GetPartnerCommissionRunResponse200ResultBreakdownItem # noqa: PLC0415
        from ..models.partner_commission_clawback import PartnerCommissionClawback # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_partner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_id = _parse_partner_id(d.pop("partnerId", UNSET))


        def _parse_partner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_name = _parse_partner_name(d.pop("partnerName", UNSET))


        def _parse_month(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        month = _parse_month(d.pop("month", UNSET))


        def _parse_period_start(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.date.fromisoformat(data)



                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_start = _parse_period_start(d.pop("periodStart", UNSET))


        def _parse_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.date.fromisoformat(data)



                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_end = _parse_period_end(d.pop("periodEnd", UNSET))


        _status = d.pop("status", UNSET)
        status: PartnerCommissionRunStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_partner_commission_run_status(_status)




        def _parse_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        basis = _parse_basis(d.pop("basis", UNSET))


        revenue_ex_gst = d.pop("revenueExGst", UNSET)

        revenue_gst = d.pop("revenueGst", UNSET)

        revenue_inc_gst = d.pop("revenueIncGst", UNSET)

        commission_ex_gst = d.pop("commissionExGst", UNSET)

        commission_gst = d.pop("commissionGst", UNSET)

        commission_inc_gst = d.pop("commissionIncGst", UNSET)

        clawback_ex_gst = d.pop("clawbackExGst", UNSET)

        clawback_gst = d.pop("clawbackGst", UNSET)

        clawback_inc_gst = d.pop("clawbackIncGst", UNSET)

        payable_ex_gst = d.pop("payableExGst", UNSET)

        payable_gst = d.pop("payableGst", UNSET)

        payable_inc_gst = d.pop("payableIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_finalised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finalised_at_type_0 = datetime.datetime.fromisoformat(data)



                return finalised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finalised_at = _parse_finalised_at(d.pop("finalisedAt", UNSET))


        def _parse_paid_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_on_type_0 = datetime.date.fromisoformat(data)



                return paid_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        paid_on = _parse_paid_on(d.pop("paidOn", UNSET))


        def _parse_paid_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paid_reference = _parse_paid_reference(d.pop("paidReference", UNSET))


        gst_shown = d.pop("gstShown", UNSET)

        _breakdown = d.pop("breakdown", UNSET)
        breakdown: list[GetPartnerCommissionRunResponse200ResultBreakdownItem] | Unset = UNSET
        if _breakdown is not UNSET:
            breakdown = []
            for breakdown_item_data in _breakdown:
                breakdown_item = GetPartnerCommissionRunResponse200ResultBreakdownItem.from_dict(breakdown_item_data)



                breakdown.append(breakdown_item)


        _clawbacks_taken = d.pop("clawbacksTaken", UNSET)
        clawbacks_taken: list[PartnerCommissionClawback] | Unset = UNSET
        if _clawbacks_taken is not UNSET:
            clawbacks_taken = []
            for clawbacks_taken_item_data in _clawbacks_taken:
                clawbacks_taken_item = PartnerCommissionClawback.from_dict(clawbacks_taken_item_data)



                clawbacks_taken.append(clawbacks_taken_item)


        get_partner_commission_run_response_200_result = cls(
            id=id,
            partner_id=partner_id,
            partner_name=partner_name,
            month=month,
            period_start=period_start,
            period_end=period_end,
            status=status,
            basis=basis,
            revenue_ex_gst=revenue_ex_gst,
            revenue_gst=revenue_gst,
            revenue_inc_gst=revenue_inc_gst,
            commission_ex_gst=commission_ex_gst,
            commission_gst=commission_gst,
            commission_inc_gst=commission_inc_gst,
            clawback_ex_gst=clawback_ex_gst,
            clawback_gst=clawback_gst,
            clawback_inc_gst=clawback_inc_gst,
            payable_ex_gst=payable_ex_gst,
            payable_gst=payable_gst,
            payable_inc_gst=payable_inc_gst,
            currency=currency,
            finalised_at=finalised_at,
            paid_on=paid_on,
            paid_reference=paid_reference,
            gst_shown=gst_shown,
            breakdown=breakdown,
            clawbacks_taken=clawbacks_taken,
        )


        get_partner_commission_run_response_200_result.additional_properties = d
        return get_partner_commission_run_response_200_result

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
