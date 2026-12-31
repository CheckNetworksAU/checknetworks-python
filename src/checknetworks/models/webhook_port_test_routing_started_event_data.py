from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_1 import check_webhook_port_test_routing_started_event_data_trunk_type_type_1
from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_1 import WebhookPortTestRoutingStartedEventDataTrunkTypeType1
from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_2_type_1 import check_webhook_port_test_routing_started_event_data_trunk_type_type_2_type_1
from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_2_type_1 import WebhookPortTestRoutingStartedEventDataTrunkTypeType2Type1
from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_3_type_1 import check_webhook_port_test_routing_started_event_data_trunk_type_type_3_type_1
from ..models.webhook_port_test_routing_started_event_data_trunk_type_type_3_type_1 import WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookPortTestRoutingStartedEventData")



@_attrs_define
class WebhookPortTestRoutingStartedEventData:
    """ 
        Attributes:
            port_reference (str | Unset): The port's reference, as `GET /ports/{reference}` takes it. Example: LNP-7K2M9Q.
            scheduled_for (datetime.datetime | None | Unset): The cutover, when the numbers move from the losing carrier and
                billing starts.
            test_from (datetime.datetime | None | Unset): When the numbers were due to start routing, as the port's
                `testFrom`.
            routing_started_at (datetime.datetime | None | Unset): When they started routing.
            numbers (list[str] | Unset):
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str | Unset): The end user's number: the one the port named in `endUser`, else the end user of
                its trunk or Residential Line. Null when there is none. Example: 100042.
            trunk (None | str | Unset): The `sipUsername` of the trunk or Residential Line the numbers route to. Example:
                trunk123456.
            trunk_type (None | Unset | WebhookPortTestRoutingStartedEventDataTrunkTypeType1 |
                WebhookPortTestRoutingStartedEventDataTrunkTypeType2Type1 |
                WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1): Whether `trunk` is a trunk, a Residential Line or a
                Teams Direct Routing service (named by its label).
     """

    port_reference: str | Unset = UNSET
    scheduled_for: datetime.datetime | None | Unset = UNSET
    test_from: datetime.datetime | None | Unset = UNSET
    routing_started_at: datetime.datetime | None | Unset = UNSET
    numbers: list[str] | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    trunk_type: None | Unset | WebhookPortTestRoutingStartedEventDataTrunkTypeType1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType2Type1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        port_reference = self.port_reference

        scheduled_for: None | str | Unset
        if isinstance(self.scheduled_for, Unset):
            scheduled_for = UNSET
        elif isinstance(self.scheduled_for, datetime.datetime):
            scheduled_for = self.scheduled_for.isoformat()
        else:
            scheduled_for = self.scheduled_for

        test_from: None | str | Unset
        if isinstance(self.test_from, Unset):
            test_from = UNSET
        elif isinstance(self.test_from, datetime.datetime):
            test_from = self.test_from.isoformat()
        else:
            test_from = self.test_from

        routing_started_at: None | str | Unset
        if isinstance(self.routing_started_at, Unset):
            routing_started_at = UNSET
        elif isinstance(self.routing_started_at, datetime.datetime):
            routing_started_at = self.routing_started_at.isoformat()
        else:
            routing_started_at = self.routing_started_at

        numbers: list[str] | Unset = UNSET
        if not isinstance(self.numbers, Unset):
            numbers = self.numbers



        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

        trunk_type: None | str | Unset
        if isinstance(self.trunk_type, Unset):
            trunk_type = UNSET
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        elif isinstance(self.trunk_type, str):
            trunk_type = self.trunk_type
        else:
            trunk_type = self.trunk_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if port_reference is not UNSET:
            field_dict["portReference"] = port_reference
        if scheduled_for is not UNSET:
            field_dict["scheduledFor"] = scheduled_for
        if test_from is not UNSET:
            field_dict["testFrom"] = test_from
        if routing_started_at is not UNSET:
            field_dict["routingStartedAt"] = routing_started_at
        if numbers is not UNSET:
            field_dict["numbers"] = numbers
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if trunk_type is not UNSET:
            field_dict["trunkType"] = trunk_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        port_reference = d.pop("portReference", UNSET)

        def _parse_scheduled_for(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_for_type_0 = datetime.datetime.fromisoformat(data)



                return scheduled_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_for = _parse_scheduled_for(d.pop("scheduledFor", UNSET))


        def _parse_test_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                test_from_type_0 = datetime.datetime.fromisoformat(data)



                return test_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        test_from = _parse_test_from(d.pop("testFrom", UNSET))


        def _parse_routing_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                routing_started_at_type_0 = datetime.datetime.fromisoformat(data)



                return routing_started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        routing_started_at = _parse_routing_started_at(d.pop("routingStartedAt", UNSET))


        numbers = cast(list[str], d.pop("numbers", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_trunk_type(data: object) -> None | Unset | WebhookPortTestRoutingStartedEventDataTrunkTypeType1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType2Type1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_1 = check_webhook_port_test_routing_started_event_data_trunk_type_type_1(data)



                return trunk_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_2_type_1 = check_webhook_port_test_routing_started_event_data_trunk_type_type_2_type_1(data)



                return trunk_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_3_type_1 = check_webhook_port_test_routing_started_event_data_trunk_type_type_3_type_1(data)



                return trunk_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookPortTestRoutingStartedEventDataTrunkTypeType1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType2Type1 | WebhookPortTestRoutingStartedEventDataTrunkTypeType3Type1, data)

        trunk_type = _parse_trunk_type(d.pop("trunkType", UNSET))


        webhook_port_test_routing_started_event_data = cls(
            port_reference=port_reference,
            scheduled_for=scheduled_for,
            test_from=test_from,
            routing_started_at=routing_started_at,
            numbers=numbers,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            trunk=trunk,
            trunk_type=trunk_type,
        )


        webhook_port_test_routing_started_event_data.additional_properties = d
        return webhook_port_test_routing_started_event_data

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
