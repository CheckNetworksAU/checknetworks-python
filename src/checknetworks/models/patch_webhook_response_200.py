from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_subscription import WebhookSubscription





T = TypeVar("T", bound="PatchWebhookResponse200")



@_attrs_define
class PatchWebhookResponse200:
    """ 
        Attributes:
            result (WebhookSubscription): A registered webhook endpoint. We return the signing secret once, at registration
                or rotation. You cannot read it afterwards. An endpoint a key limited to one end user registers belongs to that
                end user. It gets only that end user's SMS and fax events. Under `/webhooks` only keys for that end user see it.
                You can list and remove it with `/end-users/{endUser}/webhooks`.
            secret (str | Unset): Present only when `rotateSecret` was true — shown once.
     """

    result: WebhookSubscription
    secret: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_subscription import WebhookSubscription # noqa: PLC0415
        result = self.result.to_dict()

        secret = self.secret


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_subscription import WebhookSubscription # noqa: PLC0415
        d = dict(src_dict)
        result = WebhookSubscription.from_dict(d.pop("result"))




        secret = d.pop("secret", UNSET)

        patch_webhook_response_200 = cls(
            result=result,
            secret=secret,
        )


        patch_webhook_response_200.additional_properties = d
        return patch_webhook_response_200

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
