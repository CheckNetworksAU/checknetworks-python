from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GetAccountUsageByEndUserResponse200ResultsItem")



@_attrs_define
class GetAccountUsageByEndUserResponse200ResultsItem:
    """ 
        Attributes:
            end_user (None | str): The end user's number, as `/end-users` names it; `null` for your own services. Example:
                SA-000123.
            name (str):
            voice_minutes (int):
            voice_calls (int):
            data_down_bytes (int):
            data_up_bytes (int):
            sms_messages (int):
            charges_ex_gst (str): What this usage has added to your bill so far, without GST. Example: 18.40.
            charges_gst (str):  Example: 1.84.
            charges_inc_gst (str):  Example: 20.24.
     """

    end_user: None | str
    name: str
    voice_minutes: int
    voice_calls: int
    data_down_bytes: int
    data_up_bytes: int
    sms_messages: int
    charges_ex_gst: str
    charges_gst: str
    charges_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user: None | str
        end_user = self.end_user

        name = self.name

        voice_minutes = self.voice_minutes

        voice_calls = self.voice_calls

        data_down_bytes = self.data_down_bytes

        data_up_bytes = self.data_up_bytes

        sms_messages = self.sms_messages

        charges_ex_gst = self.charges_ex_gst

        charges_gst = self.charges_gst

        charges_inc_gst = self.charges_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "name": name,
            "voiceMinutes": voice_minutes,
            "voiceCalls": voice_calls,
            "dataDownBytes": data_down_bytes,
            "dataUpBytes": data_up_bytes,
            "smsMessages": sms_messages,
            "chargesExGst": charges_ex_gst,
            "chargesGst": charges_gst,
            "chargesIncGst": charges_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        name = d.pop("name")

        voice_minutes = d.pop("voiceMinutes")

        voice_calls = d.pop("voiceCalls")

        data_down_bytes = d.pop("dataDownBytes")

        data_up_bytes = d.pop("dataUpBytes")

        sms_messages = d.pop("smsMessages")

        charges_ex_gst = d.pop("chargesExGst")

        charges_gst = d.pop("chargesGst")

        charges_inc_gst = d.pop("chargesIncGst")

        get_account_usage_by_end_user_response_200_results_item = cls(
            end_user=end_user,
            name=name,
            voice_minutes=voice_minutes,
            voice_calls=voice_calls,
            data_down_bytes=data_down_bytes,
            data_up_bytes=data_up_bytes,
            sms_messages=sms_messages,
            charges_ex_gst=charges_ex_gst,
            charges_gst=charges_gst,
            charges_inc_gst=charges_inc_gst,
        )


        get_account_usage_by_end_user_response_200_results_item.additional_properties = d
        return get_account_usage_by_end_user_response_200_results_item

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
