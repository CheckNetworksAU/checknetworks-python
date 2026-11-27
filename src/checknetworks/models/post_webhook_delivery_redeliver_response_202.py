from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_delivery import WebhookDelivery





T = TypeVar("T", bound="PostWebhookDeliveryRedeliverResponse202")



@_attrs_define
class PostWebhookDeliveryRedeliverResponse202:
    """ 
        Attributes:
            result (WebhookDelivery): One attempted delivery of one event to one endpoint. We record each delivery
                before we attempt it, and we never remove it. The history survives a failed
                endpoint, and it survives the endpoint being deleted.
     """

    result: WebhookDelivery
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_delivery import WebhookDelivery # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_delivery import WebhookDelivery # noqa: PLC0415
        d = dict(src_dict)
        result = WebhookDelivery.from_dict(d.pop("result"))




        post_webhook_delivery_redeliver_response_202 = cls(
            result=result,
        )


        post_webhook_delivery_redeliver_response_202.additional_properties = d
        return post_webhook_delivery_redeliver_response_202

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
