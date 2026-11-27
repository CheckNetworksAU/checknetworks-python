from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.sms_delivery import SmsDelivery





T = TypeVar("T", bound="SetNumberSmsDeliveryResponse200")



@_attrs_define
class SetNumberSmsDeliveryResponse200:
    """ 
        Attributes:
            result (SmsDelivery): Where a mobile number's inbound SMS are delivered. A number with no method still receives
                and stores its messages (`GET /sms/{number}`). We just do not forward them.

                We sign every webhook request. The `X-Signature-256` header is `sha256=` followed by the hex HMAC-SHA256 of the
                raw request body, keyed with the number's secret. Compare it in constant time and reject a request that does not
                match.
     """

    result: SmsDelivery
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sms_delivery import SmsDelivery # noqa: PLC0415
        d = dict(src_dict)
        result = SmsDelivery.from_dict(d.pop("result"))




        set_number_sms_delivery_response_200 = cls(
            result=result,
        )


        set_number_sms_delivery_response_200.additional_properties = d
        return set_number_sms_delivery_response_200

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
