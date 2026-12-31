from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.enterprise_ethernet_build_cost_approval_currency import check_enterprise_ethernet_build_cost_approval_currency
from ..models.enterprise_ethernet_build_cost_approval_currency import EnterpriseEthernetBuildCostApprovalCurrency
from ..models.enterprise_ethernet_build_cost_approval_status import check_enterprise_ethernet_build_cost_approval_status
from ..models.enterprise_ethernet_build_cost_approval_status import EnterpriseEthernetBuildCostApprovalStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EnterpriseEthernetBuildCostApproval")



@_attrs_define
class EnterpriseEthernetBuildCostApproval:
    """ A higher fibre build cost on an Enterprise Ethernet order, after NBN assessed the premises. The order is on hold
    while it is `Pending`: approve it and the order goes on, decline it and the order is cancelled.

        Attributes:
            id (UUID): The approval's id, as `id` on `order.buildCostApprovalRequired` and as the approve and decline paths
                take it.
            status (EnterpriseEthernetBuildCostApprovalStatus): `Expired` when `respondBy` passed with no answer. The order
                is cancelled when it is `Declined` or `Expired`.
            currency (EnterpriseEthernetBuildCostApprovalCurrency):
            quoted_cost_ex_gst (str): The build cost agreed until now, ex GST: the quote's, or the last one you approved.
                Example: 4500.00.
            revised_cost_ex_gst (str): The build cost NBN now asks, ex GST. It replaces the quoted cost; it is not added to
                it. Example: 7200.00.
            note (None | str): What our staff say about it.
            respond_by (datetime.datetime | None): Answer before this, or the order is cancelled.
            requested_at (datetime.datetime | None):
            decided_at (datetime.datetime | None): When it was approved or declined, or expired. Null while it is `Pending`.
     """

    id: UUID
    status: EnterpriseEthernetBuildCostApprovalStatus
    currency: EnterpriseEthernetBuildCostApprovalCurrency
    quoted_cost_ex_gst: str
    revised_cost_ex_gst: str
    note: None | str
    respond_by: datetime.datetime | None
    requested_at: datetime.datetime | None
    decided_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        currency: str = self.currency

        quoted_cost_ex_gst = self.quoted_cost_ex_gst

        revised_cost_ex_gst = self.revised_cost_ex_gst

        note: None | str
        note = self.note

        respond_by: None | str
        if isinstance(self.respond_by, datetime.datetime):
            respond_by = self.respond_by.isoformat()
        else:
            respond_by = self.respond_by

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "currency": currency,
            "quotedCostExGst": quoted_cost_ex_gst,
            "revisedCostExGst": revised_cost_ex_gst,
            "note": note,
            "respondBy": respond_by,
            "requestedAt": requested_at,
            "decidedAt": decided_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_enterprise_ethernet_build_cost_approval_status(d.pop("status"))




        currency = check_enterprise_ethernet_build_cost_approval_currency(d.pop("currency"))




        quoted_cost_ex_gst = d.pop("quotedCostExGst")

        revised_cost_ex_gst = d.pop("revisedCostExGst")

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        def _parse_respond_by(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                respond_by_type_0 = datetime.datetime.fromisoformat(data)



                return respond_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        respond_by = _parse_respond_by(d.pop("respondBy"))


        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))


        enterprise_ethernet_build_cost_approval = cls(
            id=id,
            status=status,
            currency=currency,
            quoted_cost_ex_gst=quoted_cost_ex_gst,
            revised_cost_ex_gst=revised_cost_ex_gst,
            note=note,
            respond_by=respond_by,
            requested_at=requested_at,
            decided_at=decided_at,
        )


        enterprise_ethernet_build_cost_approval.additional_properties = d
        return enterprise_ethernet_build_cost_approval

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
