from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_sq_batch_row_input_type import check_data_sq_batch_row_input_type
from ..models.data_sq_batch_row_input_type import DataSqBatchRowInputType
from ..models.data_sq_batch_row_status import check_data_sq_batch_row_status
from ..models.data_sq_batch_row_status import DataSqBatchRowStatus
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_sq_batch_row_qualification_type_0 import DataSqBatchRowQualificationType0





T = TypeVar("T", bound="DataSqBatchRow")



@_attrs_define
class DataSqBatchRow:
    """ One row of a qualification batch and its result.

        Attributes:
            row_number (int): The row's place in the list you sent, from 1. For a batch uploaded in the portal, its line in
                the file.
            reference (None | str): Your reference for the row, as you sent it.
            input_ (str): The location id or address you sent.
            input_type (DataSqBatchRowInputType):
            status (DataSqBatchRowStatus): `unresolved` is an address that did not resolve to one location. `failed` is a
                qualification the carrier could not answer after retries. It is not a verdict on the premises.
            resolved_address (None | str): The address the row resolved to.
            detail (None | str): The result in words, as the portal shows it, such as `FTTP · class 3 · port available`.
                Example: FTTP · class 3 · port available.
            qualified_at (datetime.datetime | None):
            qualification (DataSqBatchRowQualificationType0 | None): The row's qualification summary, once it resolves to a
                location. It uses the field names of `GET /data/sq/{locId}`. Follow `href` for the full qualification. Null
                until then, and for an unresolved row.
     """

    row_number: int
    reference: None | str
    input_: str
    input_type: DataSqBatchRowInputType
    status: DataSqBatchRowStatus
    resolved_address: None | str
    detail: None | str
    qualified_at: datetime.datetime | None
    qualification: DataSqBatchRowQualificationType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_sq_batch_row_qualification_type_0 import DataSqBatchRowQualificationType0 # noqa: PLC0415
        row_number = self.row_number

        reference: None | str
        reference = self.reference

        input_ = self.input_

        input_type: str = self.input_type

        status: str = self.status

        resolved_address: None | str
        resolved_address = self.resolved_address

        detail: None | str
        detail = self.detail

        qualified_at: None | str
        if isinstance(self.qualified_at, datetime.datetime):
            qualified_at = self.qualified_at.isoformat()
        else:
            qualified_at = self.qualified_at

        qualification: dict[str, Any] | None
        if isinstance(self.qualification, DataSqBatchRowQualificationType0):
            qualification = self.qualification.to_dict()
        else:
            qualification = self.qualification


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "rowNumber": row_number,
            "reference": reference,
            "input": input_,
            "inputType": input_type,
            "status": status,
            "resolvedAddress": resolved_address,
            "detail": detail,
            "qualifiedAt": qualified_at,
            "qualification": qualification,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_sq_batch_row_qualification_type_0 import DataSqBatchRowQualificationType0 # noqa: PLC0415
        d = dict(src_dict)
        row_number = d.pop("rowNumber")

        def _parse_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reference = _parse_reference(d.pop("reference"))


        input_ = d.pop("input")

        input_type = check_data_sq_batch_row_input_type(d.pop("inputType"))




        status = check_data_sq_batch_row_status(d.pop("status"))




        def _parse_resolved_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resolved_address = _parse_resolved_address(d.pop("resolvedAddress"))


        def _parse_detail(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        detail = _parse_detail(d.pop("detail"))


        def _parse_qualified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                qualified_at_type_0 = datetime.datetime.fromisoformat(data)



                return qualified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        qualified_at = _parse_qualified_at(d.pop("qualifiedAt"))


        def _parse_qualification(data: object) -> DataSqBatchRowQualificationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qualification_type_0 = DataSqBatchRowQualificationType0.from_dict(data)



                return qualification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataSqBatchRowQualificationType0 | None, data)

        qualification = _parse_qualification(d.pop("qualification"))


        data_sq_batch_row = cls(
            row_number=row_number,
            reference=reference,
            input_=input_,
            input_type=input_type,
            status=status,
            resolved_address=resolved_address,
            detail=detail,
            qualified_at=qualified_at,
            qualification=qualification,
        )


        data_sq_batch_row.additional_properties = d
        return data_sq_batch_row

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
