from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_vpn_users_response_202_result_users_item_state import check_post_vpn_users_response_202_result_users_item_state
from ..models.post_vpn_users_response_202_result_users_item_state import PostVpnUsersResponse202ResultUsersItemState
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="PostVpnUsersResponse202ResultUsersItem")



@_attrs_define
class PostVpnUsersResponse202ResultUsersItem:
    """ 
        Attributes:
            id (UUID): The user's id, as `GET /vpn/users/{id}` and the VPN events will name it once it is made.
            display_name (str):
            state (PostVpnUsersResponse202ResultUsersItemState):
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
     """

    id: UUID
    display_name: str
    state: PostVpnUsersResponse202ResultUsersItemState
    external_ref: None | str
    metadata: Metadata
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        display_name = self.display_name

        state: str = self.state

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "displayName": display_name,
            "state": state,
            "externalRef": external_ref,
            "metadata": metadata,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        display_name = d.pop("displayName")

        state = check_post_vpn_users_response_202_result_users_item_state(d.pop("state"))




        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        post_vpn_users_response_202_result_users_item = cls(
            id=id,
            display_name=display_name,
            state=state,
            external_ref=external_ref,
            metadata=metadata,
        )


        post_vpn_users_response_202_result_users_item.additional_properties = d
        return post_vpn_users_response_202_result_users_item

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
