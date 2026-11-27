from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_export_body_format import check_create_export_body_format
from ..models.create_export_body_format import CreateExportBodyFormat
from ..models.create_export_body_type import check_create_export_body_type
from ..models.create_export_body_type import CreateExportBodyType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_export_body_filters_type_0 import CreateExportBodyFiltersType0





T = TypeVar("T", bound="CreateExportBody")



@_attrs_define
class CreateExportBody:
    """ 
        Attributes:
            type_ (CreateExportBodyType):
            from_ (datetime.datetime): The window's start. Example: 2026-01-01T00:00:00+10:00.
            format_ (CreateExportBodyFormat | Unset):  Default: 'csv'.
            to (datetime.datetime | None | Unset): The window's end. Now when absent. Example: 2026-01-31T23:59:59+10:00.
            filters (CreateExportBodyFiltersType0 | None | Unset): The list's own filters, by its query parameter names.
                Example: {'trunk': 'trunk123456'}.
     """

    type_: CreateExportBodyType
    from_: datetime.datetime
    format_: CreateExportBodyFormat | Unset = 'csv'
    to: datetime.datetime | None | Unset = UNSET
    filters: CreateExportBodyFiltersType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_export_body_filters_type_0 import CreateExportBodyFiltersType0 # noqa: PLC0415
        type_: str = self.type_

        from_ = self.from_.isoformat()

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_


        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        elif isinstance(self.to, datetime.datetime):
            to = self.to.isoformat()
        else:
            to = self.to

        filters: dict[str, Any] | None | Unset
        if isinstance(self.filters, Unset):
            filters = UNSET
        elif isinstance(self.filters, CreateExportBodyFiltersType0):
            filters = self.filters.to_dict()
        else:
            filters = self.filters


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "from": from_,
        })
        if format_ is not UNSET:
            field_dict["format"] = format_
        if to is not UNSET:
            field_dict["to"] = to
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_export_body_filters_type_0 import CreateExportBodyFiltersType0 # noqa: PLC0415
        d = dict(src_dict)
        type_ = check_create_export_body_type(d.pop("type"))




        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        _format_ = d.pop("format", UNSET)
        format_: CreateExportBodyFormat | Unset
        if isinstance(_format_,  Unset):
            format_ = UNSET
        else:
            format_ = check_create_export_body_format(_format_)




        def _parse_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_type_0 = datetime.datetime.fromisoformat(data)



                return to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        to = _parse_to(d.pop("to", UNSET))


        def _parse_filters(data: object) -> CreateExportBodyFiltersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filters_type_0 = CreateExportBodyFiltersType0.from_dict(data)



                return filters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateExportBodyFiltersType0 | None | Unset, data)

        filters = _parse_filters(d.pop("filters", UNSET))


        create_export_body = cls(
            type_=type_,
            from_=from_,
            format_=format_,
            to=to,
            filters=filters,
        )


        create_export_body.additional_properties = d
        return create_export_body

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
