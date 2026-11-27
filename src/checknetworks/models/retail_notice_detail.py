from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.retail_notice_detail_default import RetailNoticeDetailDefault
  from ..models.retail_notice_tokens_item import RetailNoticeTokensItem





T = TypeVar("T", bound="RetailNoticeDetail")



@_attrs_define
class RetailNoticeDetail:
    """ 
        Attributes:
            key (str | Unset): The notice's key, used in its path. Example: retail.invoice.
            name (str | Unset):  Example: End-user invoice email.
            group (str | Unset): The notices are grouped as in the portal. Example: End-user billing emails.
            description (str | Unset): When the notice is sent. Example: Sent to an end user with each invoice from your
                bill run, the invoice PDF attached..
            reworded (bool | Unset): Whether you have saved your own wording. False sends the Check Networks default.
                Example: False.
            required_content (list[str] | Unset): The placeholders that must stay in the subject or the body. Example: ['{{
                invoice_number }}'].
            tokens (list[RetailNoticeTokensItem] | Unset): Every placeholder the notice offers. Any other placeholder is
                refused.
            subject (str | Unset): The subject in effect. Example: Invoice {{ invoice_number }} from {{ brand }}.
            body (str | Unset): The body in effect, in Markdown. A statutory footer, where a notice has one, is added on
                every send and is not part of it. Example: Hi {{ customer_name }},

                Your invoice **{{ invoice_number }}** from {{ brand }} is attached..
            default (RetailNoticeDetailDefault | Unset): The Check Networks default wording, which a reset goes back to.
     """

    key: str | Unset = UNSET
    name: str | Unset = UNSET
    group: str | Unset = UNSET
    description: str | Unset = UNSET
    reworded: bool | Unset = UNSET
    required_content: list[str] | Unset = UNSET
    tokens: list[RetailNoticeTokensItem] | Unset = UNSET
    subject: str | Unset = UNSET
    body: str | Unset = UNSET
    default: RetailNoticeDetailDefault | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_notice_detail_default import RetailNoticeDetailDefault # noqa: PLC0415
        from ..models.retail_notice_tokens_item import RetailNoticeTokensItem # noqa: PLC0415
        key = self.key

        name = self.name

        group = self.group

        description = self.description

        reworded = self.reworded

        required_content: list[str] | Unset = UNSET
        if not isinstance(self.required_content, Unset):
            required_content = self.required_content



        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)



        subject = self.subject

        body = self.body

        default: dict[str, Any] | Unset = UNSET
        if not isinstance(self.default, Unset):
            default = self.default.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if group is not UNSET:
            field_dict["group"] = group
        if description is not UNSET:
            field_dict["description"] = description
        if reworded is not UNSET:
            field_dict["reworded"] = reworded
        if required_content is not UNSET:
            field_dict["requiredContent"] = required_content
        if tokens is not UNSET:
            field_dict["tokens"] = tokens
        if subject is not UNSET:
            field_dict["subject"] = subject
        if body is not UNSET:
            field_dict["body"] = body
        if default is not UNSET:
            field_dict["default"] = default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retail_notice_detail_default import RetailNoticeDetailDefault # noqa: PLC0415
        from ..models.retail_notice_tokens_item import RetailNoticeTokensItem # noqa: PLC0415
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        group = d.pop("group", UNSET)

        description = d.pop("description", UNSET)

        reworded = d.pop("reworded", UNSET)

        required_content = cast(list[str], d.pop("requiredContent", UNSET))


        _tokens = d.pop("tokens", UNSET)
        tokens: list[RetailNoticeTokensItem] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = RetailNoticeTokensItem.from_dict(tokens_item_data)



                tokens.append(tokens_item)


        subject = d.pop("subject", UNSET)

        body = d.pop("body", UNSET)

        _default = d.pop("default", UNSET)
        default: RetailNoticeDetailDefault | Unset
        if isinstance(_default,  Unset):
            default = UNSET
        else:
            default = RetailNoticeDetailDefault.from_dict(_default)




        retail_notice_detail = cls(
            key=key,
            name=name,
            group=group,
            description=description,
            reworded=reworded,
            required_content=required_content,
            tokens=tokens,
            subject=subject,
            body=body,
            default=default,
        )


        retail_notice_detail.additional_properties = d
        return retail_notice_detail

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
