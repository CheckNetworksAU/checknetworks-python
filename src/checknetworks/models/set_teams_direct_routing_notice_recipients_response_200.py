from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.notice_recipients_item import NoticeRecipientsItem





T = TypeVar("T", bound="SetTeamsDirectRoutingNoticeRecipientsResponse200")



@_attrs_define
class SetTeamsDirectRoutingNoticeRecipientsResponse200:
    """ 
        Attributes:
            result (list[NoticeRecipientsItem]): Each notice type that can be set at this level, with the addresses set for
                it here. Every level that has addresses for a notice hears it (the service's, its end user's and the account's),
                each address once. With none set anywhere, we email the account's technical contact, else its primary, else its
                billing contact. The data and transit notices also go to the users of the account who turned the notice on; the
                fallback contact is emailed only when no user is opted in and no address is set. Example: [{'noticeType':
                'emergencyCall', 'emails': ['noc@example.com', 'oncall@example.com']}].
     """

    result: list[NoticeRecipientsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.notice_recipients_item import NoticeRecipientsItem # noqa: PLC0415
        result = []
        for componentsschemas_notice_recipients_item_data in self.result:
            componentsschemas_notice_recipients_item = componentsschemas_notice_recipients_item_data.to_dict()
            result.append(componentsschemas_notice_recipients_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notice_recipients_item import NoticeRecipientsItem # noqa: PLC0415
        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for componentsschemas_notice_recipients_item_data in (_result):
            componentsschemas_notice_recipients_item = NoticeRecipientsItem.from_dict(componentsschemas_notice_recipients_item_data)



            result.append(componentsschemas_notice_recipients_item)


        set_teams_direct_routing_notice_recipients_response_200 = cls(
            result=result,
        )


        set_teams_direct_routing_notice_recipients_response_200.additional_properties = d
        return set_teams_direct_routing_notice_recipients_response_200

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
