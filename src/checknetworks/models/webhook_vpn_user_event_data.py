from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_vpn_user_event_data_state import check_webhook_vpn_user_event_data_state
from ..models.webhook_vpn_user_event_data_state import WebhookVpnUserEventDataState
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.webhook_vpn_user_event_data_group_type_0 import WebhookVpnUserEventDataGroupType0





T = TypeVar("T", bound="WebhookVpnUserEventData")



@_attrs_define
class WebhookVpnUserEventData:
    """ 
        Attributes:
            id (UUID): The user's id, as `POST /vpn/users` answered it.
            display_name (None | str):  Example: Jane Citizen.
            state (WebhookVpnUserEventDataState): `active` for `vpn.userReady`. `revoked` for `vpn.userRemoved`: the user is
                gone and its certificate is revoked.
            group (None | WebhookVpnUserEventDataGroupType0): The user's group. Null when it has none.
            end_user (None | str): The number of the end user the user is for. Null when none. Example: 100042.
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
            profile_ready (bool): Whether `GET /vpn/users/{id}/profile` gives a link now. Always true for `vpn.userReady`,
                and false for `vpn.userRemoved`.
            at (datetime.datetime): When the profile became ready, or the user was removed.
     """

    id: UUID
    display_name: None | str
    state: WebhookVpnUserEventDataState
    group: None | WebhookVpnUserEventDataGroupType0
    end_user: None | str
    external_ref: None | str
    metadata: Metadata
    profile_ready: bool
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.webhook_vpn_user_event_data_group_type_0 import WebhookVpnUserEventDataGroupType0 # noqa: PLC0415
        id = str(self.id)

        display_name: None | str
        display_name = self.display_name

        state: str = self.state

        group: dict[str, Any] | None
        if isinstance(self.group, WebhookVpnUserEventDataGroupType0):
            group = self.group.to_dict()
        else:
            group = self.group

        end_user: None | str
        end_user = self.end_user

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        profile_ready = self.profile_ready

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "displayName": display_name,
            "state": state,
            "group": group,
            "endUser": end_user,
            "externalRef": external_ref,
            "metadata": metadata,
            "profileReady": profile_ready,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.webhook_vpn_user_event_data_group_type_0 import WebhookVpnUserEventDataGroupType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("displayName"))


        state = check_webhook_vpn_user_event_data_state(d.pop("state"))




        def _parse_group(data: object) -> None | WebhookVpnUserEventDataGroupType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                group_type_0 = WebhookVpnUserEventDataGroupType0.from_dict(data)



                return group_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookVpnUserEventDataGroupType0, data)

        group = _parse_group(d.pop("group"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        profile_ready = d.pop("profileReady")

        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_vpn_user_event_data = cls(
            id=id,
            display_name=display_name,
            state=state,
            group=group,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            profile_ready=profile_ready,
            at=at,
        )


        webhook_vpn_user_event_data.additional_properties = d
        return webhook_vpn_user_event_data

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
