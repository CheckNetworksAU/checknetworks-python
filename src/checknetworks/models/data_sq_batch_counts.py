from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DataSqBatchCounts")



@_attrs_define
class DataSqBatchCounts:
    """ 
        Attributes:
            total (int): Rows in the batch.
            pending (int): Rows not qualified yet.
            done (int): Rows with a result, whatever it is.
            serviceable (int):
            not_serviceable (int):
            unresolved (int): Rows whose address did not resolve to one location.
            failed (int): Rows the carrier could not qualify after retries. This is not a verdict on the premises. Qualify
                the row on its own with `GET /data/sq/{locId}`.
     """

    total: int
    pending: int
    done: int
    serviceable: int
    not_serviceable: int
    unresolved: int
    failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        pending = self.pending

        done = self.done

        serviceable = self.serviceable

        not_serviceable = self.not_serviceable

        unresolved = self.unresolved

        failed = self.failed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "pending": pending,
            "done": done,
            "serviceable": serviceable,
            "notServiceable": not_serviceable,
            "unresolved": unresolved,
            "failed": failed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total")

        pending = d.pop("pending")

        done = d.pop("done")

        serviceable = d.pop("serviceable")

        not_serviceable = d.pop("notServiceable")

        unresolved = d.pop("unresolved")

        failed = d.pop("failed")

        data_sq_batch_counts = cls(
            total=total,
            pending=pending,
            done=done,
            serviceable=serviceable,
            not_serviceable=not_serviceable,
            unresolved=unresolved,
            failed=failed,
        )


        data_sq_batch_counts.additional_properties = d
        return data_sq_batch_counts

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
