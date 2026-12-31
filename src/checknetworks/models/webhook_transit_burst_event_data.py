from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_transit_burst_event_data_threshold import check_webhook_transit_burst_event_data_threshold
from ..models.webhook_transit_burst_event_data_threshold import WebhookTransitBurstEventDataThreshold
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookTransitBurstEventData")



@_attrs_define
class WebhookTransitBurstEventData:
    """ 
        Attributes:
            service_number (str): The service, as `GET /transit/services/{serviceNumber}` takes it. Example:
                IPT612021859279.
            threshold (WebhookTransitBurstEventDataThreshold): `commit` when the 95th so far passed the committed rate, so
                the month will carry a burst charge if it stays there. `burstLimit` when it reached 90% of the burst limit,
                above which traffic is held back.
            month (str): The calendar month, Brisbane time, as `YYYY-MM`. Example: 2026-01.
            p_95_to_date_mbps (float): The month's 95th percentile so far in Mbps, the higher of the two directions,
                measured as the bill measures it. It can still go up or down before the month ends.
            commit_mbps (int): The service's committed rate in Mbps.
            burst_limit_mbps (int | None): The service's burst limit in Mbps.
            estimated_burst_charge (None | str): What the month's burst would be charged, in dollars ex GST, if the 95th
                stayed where it is: each whole Mbps over the commit at the burst rate, for the days the service is live this
                month. Null when it cannot be priced yet. Example: 339.00.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            at (datetime.datetime): When the check found the threshold passed.
     """

    service_number: str
    threshold: WebhookTransitBurstEventDataThreshold
    month: str
    p_95_to_date_mbps: float
    commit_mbps: int
    burst_limit_mbps: int | None
    estimated_burst_charge: None | str
    external_ref: None | str
    metadata: Metadata
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_number = self.service_number

        threshold: str = self.threshold

        month = self.month

        p_95_to_date_mbps = self.p_95_to_date_mbps

        commit_mbps = self.commit_mbps

        burst_limit_mbps: int | None
        burst_limit_mbps = self.burst_limit_mbps

        estimated_burst_charge: None | str
        estimated_burst_charge = self.estimated_burst_charge

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "threshold": threshold,
            "month": month,
            "p95ToDateMbps": p_95_to_date_mbps,
            "commitMbps": commit_mbps,
            "burstLimitMbps": burst_limit_mbps,
            "estimatedBurstCharge": estimated_burst_charge,
            "externalRef": external_ref,
            "metadata": metadata,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        threshold = check_webhook_transit_burst_event_data_threshold(d.pop("threshold"))




        month = d.pop("month")

        p_95_to_date_mbps = d.pop("p95ToDateMbps")

        commit_mbps = d.pop("commitMbps")

        def _parse_burst_limit_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        burst_limit_mbps = _parse_burst_limit_mbps(d.pop("burstLimitMbps"))


        def _parse_estimated_burst_charge(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        estimated_burst_charge = _parse_estimated_burst_charge(d.pop("estimatedBurstCharge"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_transit_burst_event_data = cls(
            service_number=service_number,
            threshold=threshold,
            month=month,
            p_95_to_date_mbps=p_95_to_date_mbps,
            commit_mbps=commit_mbps,
            burst_limit_mbps=burst_limit_mbps,
            estimated_burst_charge=estimated_burst_charge,
            external_ref=external_ref,
            metadata=metadata,
            at=at,
        )


        webhook_transit_burst_event_data.additional_properties = d
        return webhook_transit_burst_event_data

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
