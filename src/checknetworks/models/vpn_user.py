from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.vpn_user_state import check_vpn_user_state
from ..models.vpn_user_state import VpnUserState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.vpn_user_group_type_0 import VpnUserGroupType0





T = TypeVar("T", bound="VpnUser")



@_attrs_define
class VpnUser:
    """ A VPN user, with its own certificate and profile, billed monthly.

        Attributes:
            id (UUID): The user's id.
            display_name (None | str):  Example: Jane Citizen.
            cn (str): The certificate's name. It never changes, through a rename or a move. Example: 551234-jane-citizen.
            state (VpnUserState): `provisioning` until its profile is ready, then `active`. `suspended` while we hold it for
                an unpaid account. We do not release its profile.
            group (None | VpnUserGroupType0):
            end_user (None | str): The number of the end user the seat is for, when you resell VPN. Null when none.
            end_user_name (None | str): That end user's name. Null when none.
            vpn_ip (None | str): The user's address inside the tunnel, once issued.
            profile_ready (bool): Whether GET /vpn/users/{id}/profile will give a link now.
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
            created_at (datetime.datetime | None):
            activated_at (datetime.datetime | None):
            product_sku (str | Unset): The product the seat bills against. Your price for it is the row with this
                `productSku` on `GET /account/pricing`. Example: VPN_USER.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    display_name: None | str
    cn: str
    state: VpnUserState
    group: None | VpnUserGroupType0
    end_user: None | str
    end_user_name: None | str
    vpn_ip: None | str
    profile_ready: bool
    external_ref: None | str
    metadata: Metadata
    created_at: datetime.datetime | None
    activated_at: datetime.datetime | None
    product_sku: str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.vpn_user_group_type_0 import VpnUserGroupType0 # noqa: PLC0415
        id = str(self.id)

        display_name: None | str
        display_name = self.display_name

        cn = self.cn

        state: str = self.state

        group: dict[str, Any] | None
        if isinstance(self.group, VpnUserGroupType0):
            group = self.group.to_dict()
        else:
            group = self.group

        end_user: None | str
        end_user = self.end_user

        end_user_name: None | str
        end_user_name = self.end_user_name

        vpn_ip: None | str
        vpn_ip = self.vpn_ip

        profile_ready = self.profile_ready

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        activated_at: None | str
        if isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        product_sku = self.product_sku

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "displayName": display_name,
            "cn": cn,
            "state": state,
            "group": group,
            "endUser": end_user,
            "endUserName": end_user_name,
            "vpnIp": vpn_ip,
            "profileReady": profile_ready,
            "externalRef": external_ref,
            "metadata": metadata,
            "createdAt": created_at,
            "activatedAt": activated_at,
        })
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.vpn_user_group_type_0 import VpnUserGroupType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("displayName"))


        cn = d.pop("cn")

        state = check_vpn_user_state(d.pop("state"))




        def _parse_group(data: object) -> None | VpnUserGroupType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                group_type_0 = VpnUserGroupType0.from_dict(data)



                return group_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VpnUserGroupType0, data)

        group = _parse_group(d.pop("group"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_end_user_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName"))


        def _parse_vpn_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vpn_ip = _parse_vpn_ip(d.pop("vpnIp"))


        profile_ready = d.pop("profileReady")

        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_activated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activated_at_type_0 = datetime.datetime.fromisoformat(data)



                return activated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        activated_at = _parse_activated_at(d.pop("activatedAt"))


        product_sku = d.pop("productSku", UNSET)

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        vpn_user = cls(
            id=id,
            display_name=display_name,
            cn=cn,
            state=state,
            group=group,
            end_user=end_user,
            end_user_name=end_user_name,
            vpn_ip=vpn_ip,
            profile_ready=profile_ready,
            external_ref=external_ref,
            metadata=metadata,
            created_at=created_at,
            activated_at=activated_at,
            product_sku=product_sku,
            brand=brand,
        )


        vpn_user.additional_properties = d
        return vpn_user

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
