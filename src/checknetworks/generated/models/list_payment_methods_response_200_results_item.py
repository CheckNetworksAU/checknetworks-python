from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_payment_methods_response_200_results_item_type import check_list_payment_methods_response_200_results_item_type
from ..models.list_payment_methods_response_200_results_item_type import ListPaymentMethodsResponse200ResultsItemType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ListPaymentMethodsResponse200ResultsItem")



@_attrs_define
class ListPaymentMethodsResponse200ResultsItem:
    """ 
        Attributes:
            id (UUID | Unset): The method's public id.
            type_ (ListPaymentMethodsResponse200ResultsItemType | Unset):
            label (str | Unset):  Example: Visa ending 4242.
            status (str | Unset):
            is_default (bool | Unset):
     """

    id: UUID | Unset = UNSET
    type_: ListPaymentMethodsResponse200ResultsItemType | Unset = UNSET
    label: str | Unset = UNSET
    status: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        label = self.label

        status = self.status

        is_default = self.is_default


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if label is not UNSET:
            field_dict["label"] = label
        if status is not UNSET:
            field_dict["status"] = status
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _type_ = d.pop("type", UNSET)
        type_: ListPaymentMethodsResponse200ResultsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_list_payment_methods_response_200_results_item_type(_type_)




        label = d.pop("label", UNSET)

        status = d.pop("status", UNSET)

        is_default = d.pop("isDefault", UNSET)

        list_payment_methods_response_200_results_item = cls(
            id=id,
            type_=type_,
            label=label,
            status=status,
            is_default=is_default,
        )


        list_payment_methods_response_200_results_item.additional_properties = d
        return list_payment_methods_response_200_results_item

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
