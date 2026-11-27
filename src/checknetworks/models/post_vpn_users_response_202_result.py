from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_vpn_users_response_202_result_status import check_post_vpn_users_response_202_result_status
from ..models.post_vpn_users_response_202_result_status import PostVpnUsersResponse202ResultStatus
from typing import cast

if TYPE_CHECKING:
  from ..models.post_vpn_users_response_202_result_group import PostVpnUsersResponse202ResultGroup
  from ..models.post_vpn_users_response_202_result_users_item import PostVpnUsersResponse202ResultUsersItem





T = TypeVar("T", bound="PostVpnUsersResponse202Result")



@_attrs_define
class PostVpnUsersResponse202Result:
    """ 
        Attributes:
            status (PostVpnUsersResponse202ResultStatus):
            group (PostVpnUsersResponse202ResultGroup):
            end_user (None | str): The end user's number; null when none.
            end_user_name (None | str):
            users (list[PostVpnUsersResponse202ResultUsersItem]):
            seat_price_ex_gst (None | str): Each user's monthly price, ex GST. Null when no price is set for your account.
                Example: 10.00.
            seat_price_gst (None | str):
            seat_price_inc_gst (None | str):
            monthly_price_ex_gst (None | str): What this order adds to your monthly bill, ex GST. Example: 20.00.
            monthly_price_gst (None | str):
            monthly_price_inc_gst (None | str):
            currency (str):  Example: AUD.
            message (str):
     """

    status: PostVpnUsersResponse202ResultStatus
    group: PostVpnUsersResponse202ResultGroup
    end_user: None | str
    end_user_name: None | str
    users: list[PostVpnUsersResponse202ResultUsersItem]
    seat_price_ex_gst: None | str
    seat_price_gst: None | str
    seat_price_inc_gst: None | str
    monthly_price_ex_gst: None | str
    monthly_price_gst: None | str
    monthly_price_inc_gst: None | str
    currency: str
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_vpn_users_response_202_result_group import PostVpnUsersResponse202ResultGroup # noqa: PLC0415
        from ..models.post_vpn_users_response_202_result_users_item import PostVpnUsersResponse202ResultUsersItem # noqa: PLC0415
        status: str = self.status

        group = self.group.to_dict()

        end_user: None | str
        end_user = self.end_user

        end_user_name: None | str
        end_user_name = self.end_user_name

        users = []
        for users_item_data in self.users:
            users_item = users_item_data.to_dict()
            users.append(users_item)



        seat_price_ex_gst: None | str
        seat_price_ex_gst = self.seat_price_ex_gst

        seat_price_gst: None | str
        seat_price_gst = self.seat_price_gst

        seat_price_inc_gst: None | str
        seat_price_inc_gst = self.seat_price_inc_gst

        monthly_price_ex_gst: None | str
        monthly_price_ex_gst = self.monthly_price_ex_gst

        monthly_price_gst: None | str
        monthly_price_gst = self.monthly_price_gst

        monthly_price_inc_gst: None | str
        monthly_price_inc_gst = self.monthly_price_inc_gst

        currency = self.currency

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "group": group,
            "endUser": end_user,
            "endUserName": end_user_name,
            "users": users,
            "seatPriceExGst": seat_price_ex_gst,
            "seatPriceGst": seat_price_gst,
            "seatPriceIncGst": seat_price_inc_gst,
            "monthlyPriceExGst": monthly_price_ex_gst,
            "monthlyPriceGst": monthly_price_gst,
            "monthlyPriceIncGst": monthly_price_inc_gst,
            "currency": currency,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_vpn_users_response_202_result_group import PostVpnUsersResponse202ResultGroup # noqa: PLC0415
        from ..models.post_vpn_users_response_202_result_users_item import PostVpnUsersResponse202ResultUsersItem # noqa: PLC0415
        d = dict(src_dict)
        status = check_post_vpn_users_response_202_result_status(d.pop("status"))




        group = PostVpnUsersResponse202ResultGroup.from_dict(d.pop("group"))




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


        users = []
        _users = d.pop("users")
        for users_item_data in (_users):
            users_item = PostVpnUsersResponse202ResultUsersItem.from_dict(users_item_data)



            users.append(users_item)


        def _parse_seat_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seat_price_ex_gst = _parse_seat_price_ex_gst(d.pop("seatPriceExGst"))


        def _parse_seat_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seat_price_gst = _parse_seat_price_gst(d.pop("seatPriceGst"))


        def _parse_seat_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seat_price_inc_gst = _parse_seat_price_inc_gst(d.pop("seatPriceIncGst"))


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

        message = d.pop("message")

        post_vpn_users_response_202_result = cls(
            status=status,
            group=group,
            end_user=end_user,
            end_user_name=end_user_name,
            users=users,
            seat_price_ex_gst=seat_price_ex_gst,
            seat_price_gst=seat_price_gst,
            seat_price_inc_gst=seat_price_inc_gst,
            monthly_price_ex_gst=monthly_price_ex_gst,
            monthly_price_gst=monthly_price_gst,
            monthly_price_inc_gst=monthly_price_inc_gst,
            currency=currency,
            message=message,
        )


        post_vpn_users_response_202_result.additional_properties = d
        return post_vpn_users_response_202_result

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
