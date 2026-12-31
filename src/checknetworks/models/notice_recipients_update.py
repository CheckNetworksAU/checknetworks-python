from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.notice_recipients_update_notice_type import check_notice_recipients_update_notice_type
from ..models.notice_recipients_update_notice_type import NoticeRecipientsUpdateNoticeType
from typing import cast






T = TypeVar("T", bound="NoticeRecipientsUpdate")



@_attrs_define
class NoticeRecipientsUpdate:
    """ One notice type's addresses at this level, replacing those set. An empty list clears them.

        Example:
            {'noticeType': 'emergencyCall', 'emails': ['noc@example.com']}

        Attributes:
            notice_type (NoticeRecipientsUpdateNoticeType): A type this level can set. `recordingDeliveryFailing`,
                `connectionProblems` and `webhookEndpointDisabled` are account only; `smsDeliveryFailing` is set on the account
                and an end user, not a service; `emergencyCall` is not set on a data or transit service; the data types are not
                set on a trunk, line or transit service; `transitDown` is set on a transit service, not a data service or a
                voice one; the `hostedPbx` types are set on the account, an end user and a hosted PBX, which sets no other. Any
                other is `422`.
            emails (list[str]):
     """

    notice_type: NoticeRecipientsUpdateNoticeType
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
        notice_type = check_notice_recipients_update_notice_type(d.pop("noticeType"))




        emails = cast(list[str], d.pop("emails"))


        notice_recipients_update = cls(
            notice_type=notice_type,
            emails=emails,
        )


        notice_recipients_update.additional_properties = d
        return notice_recipients_update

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
