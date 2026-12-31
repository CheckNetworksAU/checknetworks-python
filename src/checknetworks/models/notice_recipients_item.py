from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.notice_recipients_item_notice_type import check_notice_recipients_item_notice_type
from ..models.notice_recipients_item_notice_type import NoticeRecipientsItemNoticeType
from typing import cast






T = TypeVar("T", bound="NoticeRecipientsItem")



@_attrs_define
class NoticeRecipientsItem:
    """ 
        Attributes:
            notice_type (NoticeRecipientsItemNoticeType): `emergencyCall`: a trunk or line dialled 000, 112 or 106 (account,
                end user, trunk and line). `recordingDeliveryFailing`: call recordings stopped reaching your own storage
                (account only). `outage`: a network outage or planned maintenance affecting a data service.
                `serviceDegradation`: a data service may be slower at peak times. `orderActionRequired`: a data order is waiting
                on you. `carrierCease`: the carrier ceased, or will cease, a data service you did not ask to cease.
                `ontUpgrade`: an ONT upgrade finished or failed. `serviceOffline`: a data service offline for 10 minutes, and
                back online. These six are set at the account, an end user and a data service. `connectionProblems`: the daily
                Connection Problems alert (account only). `transitDown`: an IP transit BGP session or link went down, and came
                back (account, end user and transit service). `webhookEndpointDisabled`: one of your webhook endpoints started
                failing, or was turned off after repeated failed deliveries (account only). `smsDeliveryFailing`: a number's
                texts stopped reaching a Microsoft Teams user or channel, or a text reached nobody in Teams (account and end
                user; for an end user's number, both hear it). `hostedPbxOutage`: a hosted PBX's phones stopped working, and are
                working again. `hostedPbxSuspended`: a hosted PBX was suspended or restored, by you, by us or with its account.
                `hostedPbxSpendCap`: a hosted PBX reached its spend cap; PBXs have no spend cap yet, so this isn't sent. These
                three are set at the account, an end user and a hosted PBX, and are listed once Hosted PBX is on sale.
            emails (list[str]):
     """

    notice_type: NoticeRecipientsItemNoticeType
    emails: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        notice_type: str = self.notice_type

        emails = self.emails




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "noticeType": notice_type,
            "emails": emails,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        notice_type = check_notice_recipients_item_notice_type(d.pop("noticeType"))




        emails = cast(list[str], d.pop("emails"))


        notice_recipients_item = cls(
            notice_type=notice_type,
            emails=emails,
        )


        notice_recipients_item.additional_properties = d
        return notice_recipients_item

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
