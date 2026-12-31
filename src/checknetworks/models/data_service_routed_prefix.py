from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_routed_prefix_prefix_length import check_data_service_routed_prefix_prefix_length
from ..models.data_service_routed_prefix_prefix_length import DataServiceRoutedPrefixPrefixLength
from ..models.data_service_routed_prefix_status import check_data_service_routed_prefix_status
from ..models.data_service_routed_prefix_status import DataServiceRoutedPrefixStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="DataServiceRoutedPrefix")



@_attrs_define
class DataServiceRoutedPrefix:
    """ A routed IPv4 block on a data service, routed to its static IPv4 address:
    a single address (`32`), or a `/30`, `/29`, `/28` or `/27`. A block that
    takes the service to 16 or more extra addresses waits for our approval
    (`pending`), and nothing is added or charged until we approve it.

        Attributes:
            id (UUID): The block's id, for `DELETE /data/services/{ref}/routed-prefixes/{id}`. Example:
                3f6c1a52-8d0e-4b8f-9a77-0f1f6e2d9c41.
            prefix (None | str): The block, once added. Null while it waits for our approval, or once declined. Example:
                203.0.113.8/29.
            prefix_length (DataServiceRoutedPrefixPrefixLength): The block's size. Example: 29.
            addresses (int): Every address in the block, as the 64-address limit counts them. Example: 8.
            usable_addresses (int): The addresses the price is counted on, the block less two (1 for a single address).
                Example: 6.
            status (DataServiceRoutedPrefixStatus): `active`: routed and charged. `pending`: waiting for our approval.
                `declined`: we declined it, with `declineReason`; it is listed for 30
                days after.
                 Example: active.
            justification (None | str): Why the addresses are needed, as given with a request that waits for our approval.
            decline_reason (None | str): Why we declined it. Null unless `status` is `declined`.
            requested_at (datetime.datetime | None):  Example: 2026-12-18T09:30:00+10:00.
            decided_at (datetime.datetime | None): When we approved or declined it. Null for a block added at once.
            added_at (datetime.datetime | None): When it was routed and its charge started. Example:
                2026-12-18T09:30:00+10:00.
     """

    id: UUID
    prefix: None | str
    prefix_length: DataServiceRoutedPrefixPrefixLength
    addresses: int
    usable_addresses: int
    status: DataServiceRoutedPrefixStatus
    justification: None | str
    decline_reason: None | str
    requested_at: datetime.datetime | None
    decided_at: datetime.datetime | None
    added_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        prefix: None | str
        prefix = self.prefix

        prefix_length: int = self.prefix_length

        addresses = self.addresses

        usable_addresses = self.usable_addresses

        status: str = self.status

        justification: None | str
        justification = self.justification

        decline_reason: None | str
        decline_reason = self.decline_reason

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

        added_at: None | str
        if isinstance(self.added_at, datetime.datetime):
            added_at = self.added_at.isoformat()
        else:
            added_at = self.added_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "prefix": prefix,
            "prefixLength": prefix_length,
            "addresses": addresses,
            "usableAddresses": usable_addresses,
            "status": status,
            "justification": justification,
            "declineReason": decline_reason,
            "requestedAt": requested_at,
            "decidedAt": decided_at,
            "addedAt": added_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_prefix(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prefix = _parse_prefix(d.pop("prefix"))


        prefix_length = check_data_service_routed_prefix_prefix_length(d.pop("prefixLength"))




        addresses = d.pop("addresses")

        usable_addresses = d.pop("usableAddresses")

        status = check_data_service_routed_prefix_status(d.pop("status"))




        def _parse_justification(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        justification = _parse_justification(d.pop("justification"))


        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decline_reason = _parse_decline_reason(d.pop("declineReason"))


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


        def _parse_added_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                added_at_type_0 = datetime.datetime.fromisoformat(data)



                return added_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        added_at = _parse_added_at(d.pop("addedAt"))


        data_service_routed_prefix = cls(
            id=id,
            prefix=prefix,
            prefix_length=prefix_length,
            addresses=addresses,
            usable_addresses=usable_addresses,
            status=status,
            justification=justification,
            decline_reason=decline_reason,
            requested_at=requested_at,
            decided_at=decided_at,
            added_at=added_at,
        )


        data_service_routed_prefix.additional_properties = d
        return data_service_routed_prefix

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
