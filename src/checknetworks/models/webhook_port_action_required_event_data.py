from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_port_action_required_event_data_action import check_webhook_port_action_required_event_data_action
from ..models.webhook_port_action_required_event_data_action import WebhookPortActionRequiredEventDataAction
from ..models.webhook_port_action_required_event_data_direction import check_webhook_port_action_required_event_data_direction
from ..models.webhook_port_action_required_event_data_direction import WebhookPortActionRequiredEventDataDirection
from ..models.webhook_port_action_required_event_data_trunk_type_type_1 import check_webhook_port_action_required_event_data_trunk_type_type_1
from ..models.webhook_port_action_required_event_data_trunk_type_type_1 import WebhookPortActionRequiredEventDataTrunkTypeType1
from ..models.webhook_port_action_required_event_data_trunk_type_type_2_type_1 import check_webhook_port_action_required_event_data_trunk_type_type_2_type_1
from ..models.webhook_port_action_required_event_data_trunk_type_type_2_type_1 import WebhookPortActionRequiredEventDataTrunkTypeType2Type1
from ..models.webhook_port_action_required_event_data_trunk_type_type_3_type_1 import check_webhook_port_action_required_event_data_trunk_type_type_3_type_1
from ..models.webhook_port_action_required_event_data_trunk_type_type_3_type_1 import WebhookPortActionRequiredEventDataTrunkTypeType3Type1
from ..models.webhook_port_action_required_event_data_waiting_on import check_webhook_port_action_required_event_data_waiting_on
from ..models.webhook_port_action_required_event_data_waiting_on import WebhookPortActionRequiredEventDataWaitingOn
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.port_step import PortStep





T = TypeVar("T", bound="WebhookPortActionRequiredEventData")



@_attrs_define
class WebhookPortActionRequiredEventData:
    """ 
        Attributes:
            port_reference (str | Unset): The port's reference, as `GET /ports/{reference}` takes it. Example: LNP-7K2M9Q.
            order_id (str | Unset): The id `order.statusChanged` names the same port by.
            direction (WebhookPortActionRequiredEventDataDirection | Unset):
            step (PortStep | Unset): A port state as the port webhooks name it.
            waiting_on (WebhookPortActionRequiredEventDataWaitingOn | Unset):
            action (WebhookPortActionRequiredEventDataAction | Unset): What is needed. For `enterVerificationCode`, confirm
                the code with `POST /ports/{reference}/confirm`. For `openPort`, read the port for what it needs.
            action_description (None | str | Unset): The same, in plain words. Example: Enter the verification code the
                number's holder was sent..
            expires_at (datetime.datetime | None | Unset): When the verification code lapses. That is 30 minutes after it
                was sent. Send a fresh one with `POST /ports/{reference}/verification-code`.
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
            trunk (None | str | Unset): The `sipUsername` of the trunk or Residential Line the numbers land on. Example:
                trunk123456.
            trunk_type (None | Unset | WebhookPortActionRequiredEventDataTrunkTypeType1 |
                WebhookPortActionRequiredEventDataTrunkTypeType2Type1 | WebhookPortActionRequiredEventDataTrunkTypeType3Type1):
                Whether `trunk` is a trunk, a Residential Line or a Teams Direct Routing service (named by its label).
     """

    port_reference: str | Unset = UNSET
    order_id: str | Unset = UNSET
    direction: WebhookPortActionRequiredEventDataDirection | Unset = UNSET
    step: PortStep | Unset = UNSET
    waiting_on: WebhookPortActionRequiredEventDataWaitingOn | Unset = UNSET
    action: WebhookPortActionRequiredEventDataAction | Unset = UNSET
    action_description: None | str | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    numbers: list[str] | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    trunk_type: None | Unset | WebhookPortActionRequiredEventDataTrunkTypeType1 | WebhookPortActionRequiredEventDataTrunkTypeType2Type1 | WebhookPortActionRequiredEventDataTrunkTypeType3Type1 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_step import PortStep # noqa: PLC0415
        port_reference = self.port_reference

        order_id = self.order_id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        step: dict[str, Any] | Unset = UNSET
        if not isinstance(self.step, Unset):
            step = self.step.to_dict()

        waiting_on: str | Unset = UNSET
        if not isinstance(self.waiting_on, Unset):
            waiting_on = self.waiting_on


        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        action_description: None | str | Unset
        if isinstance(self.action_description, Unset):
            action_description = UNSET
        else:
            action_description = self.action_description

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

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
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if step is not UNSET:
            field_dict["step"] = step
        if waiting_on is not UNSET:
            field_dict["waitingOn"] = waiting_on
        if action is not UNSET:
            field_dict["action"] = action
        if action_description is not UNSET:
            field_dict["actionDescription"] = action_description
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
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
        from ..models.port_step import PortStep # noqa: PLC0415
        d = dict(src_dict)
        port_reference = d.pop("portReference", UNSET)

        order_id = d.pop("orderId", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: WebhookPortActionRequiredEventDataDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_webhook_port_action_required_event_data_direction(_direction)




        _step = d.pop("step", UNSET)
        step: PortStep | Unset
        if isinstance(_step,  Unset):
            step = UNSET
        else:
            step = PortStep.from_dict(_step)




        _waiting_on = d.pop("waitingOn", UNSET)
        waiting_on: WebhookPortActionRequiredEventDataWaitingOn | Unset
        if isinstance(_waiting_on,  Unset):
            waiting_on = UNSET
        else:
            waiting_on = check_webhook_port_action_required_event_data_waiting_on(_waiting_on)




        _action = d.pop("action", UNSET)
        action: WebhookPortActionRequiredEventDataAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_webhook_port_action_required_event_data_action(_action)




        def _parse_action_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action_description = _parse_action_description(d.pop("actionDescription", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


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


        def _parse_trunk_type(data: object) -> None | Unset | WebhookPortActionRequiredEventDataTrunkTypeType1 | WebhookPortActionRequiredEventDataTrunkTypeType2Type1 | WebhookPortActionRequiredEventDataTrunkTypeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_1 = check_webhook_port_action_required_event_data_trunk_type_type_1(data)



                return trunk_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_2_type_1 = check_webhook_port_action_required_event_data_trunk_type_type_2_type_1(data)



                return trunk_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trunk_type_type_3_type_1 = check_webhook_port_action_required_event_data_trunk_type_type_3_type_1(data)



                return trunk_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookPortActionRequiredEventDataTrunkTypeType1 | WebhookPortActionRequiredEventDataTrunkTypeType2Type1 | WebhookPortActionRequiredEventDataTrunkTypeType3Type1, data)

        trunk_type = _parse_trunk_type(d.pop("trunkType", UNSET))


        webhook_port_action_required_event_data = cls(
            port_reference=port_reference,
            order_id=order_id,
            direction=direction,
            step=step,
            waiting_on=waiting_on,
            action=action,
            action_description=action_description,
            expires_at=expires_at,
            numbers=numbers,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            trunk=trunk,
            trunk_type=trunk_type,
        )


        webhook_port_action_required_event_data.additional_properties = d
        return webhook_port_action_required_event_data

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
