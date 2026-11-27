from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_compliance_dfv_statement_channel_body_type import check_post_compliance_dfv_statement_channel_body_type
from ..models.post_compliance_dfv_statement_channel_body_type import PostComplianceDfvStatementChannelBodyType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostComplianceDfvStatementChannelBody")



@_attrs_define
class PostComplianceDfvStatementChannelBody:
    """ 
        Attributes:
            type_ (PostComplianceDfvStatementChannelBodyType):
            label (str):
            value (str):
            hours (None | str | Unset):
            connects_to_individual (bool | Unset):  Default: False.
            supports_callback (bool | Unset):  Default: False.
     """

    type_: PostComplianceDfvStatementChannelBodyType
    label: str
    value: str
    hours: None | str | Unset = UNSET
    connects_to_individual: bool | Unset = False
    supports_callback: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        label = self.label

        value = self.value

        hours: None | str | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        else:
            hours = self.hours

        connects_to_individual = self.connects_to_individual

        supports_callback = self.supports_callback


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "label": label,
            "value": value,
        })
        if hours is not UNSET:
            field_dict["hours"] = hours
        if connects_to_individual is not UNSET:
            field_dict["connectsToIndividual"] = connects_to_individual
        if supports_callback is not UNSET:
            field_dict["supportsCallback"] = supports_callback

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_post_compliance_dfv_statement_channel_body_type(d.pop("type"))




        label = d.pop("label")

        value = d.pop("value")

        def _parse_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))


        connects_to_individual = d.pop("connectsToIndividual", UNSET)

        supports_callback = d.pop("supportsCallback", UNSET)

        post_compliance_dfv_statement_channel_body = cls(
            type_=type_,
            label=label,
            value=value,
            hours=hours,
            connects_to_individual=connects_to_individual,
            supports_callback=supports_callback,
        )


        post_compliance_dfv_statement_channel_body.additional_properties = d
        return post_compliance_dfv_statement_channel_body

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
