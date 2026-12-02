from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.vpn_group_access_mode import check_vpn_group_access_mode
from ..models.vpn_group_access_mode import VpnGroupAccessMode
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PostVpnGroupDedicatedIpResponse200Result")



@_attrs_define
class PostVpnGroupDedicatedIpResponse200Result:
    """ 
        Attributes:
            id (UUID): The group's id.
            name (str):  Example: Head office.
            access_mode (VpnGroupAccessMode): With `split`, only `destinations` go through the tunnel. With `full`, all the
                user's internet traffic does.
            destinations (list[str]): For a `split` group, the networks its users reach through the tunnel, as CIDRs. A bare
                address is a /32. Empty for a `full` group.
            notes (None | str):
            dedicated_egress_ip (None | str): The group's own public address on the internet, when it has one (billed
                monthly). Add one with `POST /vpn/groups/{id}/dedicated-ip`, and release it with `DELETE` on the same path. Null
                when it has none.
            user_count (int): The group's users, not counting removed ones.
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            monthly_price_ex_gst (None | str): The dedicated IP's monthly price, ex GST. Null when no price is set for your
                account. Example: 5.00.
            monthly_price_gst (None | str):
            monthly_price_inc_gst (None | str):
            currency (str):  Example: AUD.
     """

    id: UUID
    name: str
    access_mode: VpnGroupAccessMode
    destinations: list[str]
    notes: None | str
    dedicated_egress_ip: None | str
    user_count: int
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    monthly_price_ex_gst: None | str
    monthly_price_gst: None | str
    monthly_price_inc_gst: None | str
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        access_mode: str = self.access_mode

        destinations = self.destinations



        notes: None | str
        notes = self.notes

        dedicated_egress_ip: None | str
        dedicated_egress_ip = self.dedicated_egress_ip

        user_count = self.user_count

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        monthly_price_ex_gst: None | str
        monthly_price_ex_gst = self.monthly_price_ex_gst

        monthly_price_gst: None | str
        monthly_price_gst = self.monthly_price_gst

        monthly_price_inc_gst: None | str
        monthly_price_inc_gst = self.monthly_price_inc_gst

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "accessMode": access_mode,
            "destinations": destinations,
            "notes": notes,
            "dedicatedEgressIp": dedicated_egress_ip,
            "userCount": user_count,
            "createdAt": created_at,
            "updatedAt": updated_at,
            "monthlyPriceExGst": monthly_price_ex_gst,
            "monthlyPriceGst": monthly_price_gst,
            "monthlyPriceIncGst": monthly_price_inc_gst,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        access_mode = check_vpn_group_access_mode(d.pop("accessMode"))




        destinations = cast(list[str], d.pop("destinations"))


        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        def _parse_dedicated_egress_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dedicated_egress_ip = _parse_dedicated_egress_ip(d.pop("dedicatedEgressIp"))


        user_count = d.pop("userCount")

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


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        def _parse_monthly_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_ex_gst = _parse_monthly_price_ex_gst(d.pop("monthlyPriceExGst"))


        def _parse_monthly_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_gst = _parse_monthly_price_gst(d.pop("monthlyPriceGst"))


        def _parse_monthly_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_inc_gst = _parse_monthly_price_inc_gst(d.pop("monthlyPriceIncGst"))


        currency = d.pop("currency")

        post_vpn_group_dedicated_ip_response_200_result = cls(
            id=id,
            name=name,
            access_mode=access_mode,
            destinations=destinations,
            notes=notes,
            dedicated_egress_ip=dedicated_egress_ip,
            user_count=user_count,
            created_at=created_at,
            updated_at=updated_at,
            monthly_price_ex_gst=monthly_price_ex_gst,
            monthly_price_gst=monthly_price_gst,
            monthly_price_inc_gst=monthly_price_inc_gst,
            currency=currency,
        )


        post_vpn_group_dedicated_ip_response_200_result.additional_properties = d
        return post_vpn_group_dedicated_ip_response_200_result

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
