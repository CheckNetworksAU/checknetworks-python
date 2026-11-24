from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_outage_subscription_body_channel import check_post_outage_subscription_body_channel
from ..models.post_outage_subscription_body_channel import PostOutageSubscriptionBodyChannel
from ..models.post_outage_subscription_body_scope import check_post_outage_subscription_body_scope
from ..models.post_outage_subscription_body_scope import PostOutageSubscriptionBodyScope
from typing import cast






T = TypeVar("T", bound="PostOutageSubscriptionBody")



@_attrs_define
class PostOutageSubscriptionBody:
    """ 
        Attributes:
            channel (PostOutageSubscriptionBodyChannel):
            address (str): An email address for `email`; an Australian mobile for `sms`, in any common format. Example: 0412
                345 678.
            scope (PostOutageSubscriptionBodyScope): Which outages to be told of.
     """

    channel: PostOutageSubscriptionBodyChannel
    address: str
    scope: PostOutageSubscriptionBodyScope
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        address = self.address

        scope: str = self.scope


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "address": address,
            "scope": scope,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = check_post_outage_subscription_body_channel(d.pop("channel"))




        address = d.pop("address")

        scope = check_post_outage_subscription_body_scope(d.pop("scope"))




        post_outage_subscription_body = cls(
            channel=channel,
            address=address,
            scope=scope,
        )


        post_outage_subscription_body.additional_properties = d
        return post_outage_subscription_body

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
