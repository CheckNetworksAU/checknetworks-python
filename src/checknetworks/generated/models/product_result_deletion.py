from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_result_deletion_deleted_method import check_product_result_deletion_deleted_method
from ..models.product_result_deletion_deleted_method import ProductResultDeletionDeletedMethod
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ProductResultDeletion")



@_attrs_define
class ProductResultDeletion:
    """ 
        Attributes:
            deleted_date_time (datetime.datetime | Unset): When the Product Instance was Deleted
            deleted_method (ProductResultDeletionDeletedMethod | Unset): Why/How this Product Instance was Deleted. Example:
                Disconnect.
            gaining_access_seeker (str | Unset): The nbn Reference of the Access Seeker that this service transferred to.
                Associated with the EPID MNP Allocated Value 4-Character reference.
                For 'Service Transfer' and 'Service Transfer Reversal'.
     """

    deleted_date_time: datetime.datetime | Unset = UNSET
    deleted_method: ProductResultDeletionDeletedMethod | Unset = UNSET
    gaining_access_seeker: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        deleted_date_time: str | Unset = UNSET
        if not isinstance(self.deleted_date_time, Unset):
            deleted_date_time = self.deleted_date_time.isoformat()

        deleted_method: str | Unset = UNSET
        if not isinstance(self.deleted_method, Unset):
            deleted_method = self.deleted_method


        gaining_access_seeker = self.gaining_access_seeker


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if deleted_date_time is not UNSET:
            field_dict["deletedDateTime"] = deleted_date_time
        if deleted_method is not UNSET:
            field_dict["deletedMethod"] = deleted_method
        if gaining_access_seeker is not UNSET:
            field_dict["gainingAccessSeeker"] = gaining_access_seeker

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _deleted_date_time = d.pop("deletedDateTime", UNSET)
        deleted_date_time: datetime.datetime | Unset
        if isinstance(_deleted_date_time,  Unset):
            deleted_date_time = UNSET
        else:
            deleted_date_time = datetime.datetime.fromisoformat(_deleted_date_time)




        _deleted_method = d.pop("deletedMethod", UNSET)
        deleted_method: ProductResultDeletionDeletedMethod | Unset
        if isinstance(_deleted_method,  Unset):
            deleted_method = UNSET
        else:
            deleted_method = check_product_result_deletion_deleted_method(_deleted_method)




        gaining_access_seeker = d.pop("gainingAccessSeeker", UNSET)

        product_result_deletion = cls(
            deleted_date_time=deleted_date_time,
            deleted_method=deleted_method,
            gaining_access_seeker=gaining_access_seeker,
        )


        product_result_deletion.additional_properties = d
        return product_result_deletion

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
