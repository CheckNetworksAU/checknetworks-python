from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cdr_export_cadence import CdrExportCadence
from ..models.cdr_export_cadence import check_cdr_export_cadence
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CdrExport")



@_attrs_define
class CdrExport:
    """ One scheduled call record export to our SFTP server.

        Attributes:
            cadence (CdrExportCadence | Unset):
            description (str | Unset): When the export runs and what it covers.
            active (bool | Unset): Whether the export runs.
            brand (None | Unset | UUID): The brand whose calls the export covers, by its id from `GET /brands`. Null for the
                export of every brand's calls.
            folder (None | str | Unset): The folder on the SFTP server a brand's files are in. Null for the export of every
                brand's calls, and until the brand's first export is turned on. Example: riverside-broadband.
     """

    cadence: CdrExportCadence | Unset = UNSET
    description: str | Unset = UNSET
    active: bool | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    folder: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cadence: str | Unset = UNSET
        if not isinstance(self.cadence, Unset):
            cadence = self.cadence


        description = self.description

        active = self.active

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        folder: None | str | Unset
        if isinstance(self.folder, Unset):
            folder = UNSET
        else:
            folder = self.folder


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cadence is not UNSET:
            field_dict["cadence"] = cadence
        if description is not UNSET:
            field_dict["description"] = description
        if active is not UNSET:
            field_dict["active"] = active
        if brand is not UNSET:
            field_dict["brand"] = brand
        if folder is not UNSET:
            field_dict["folder"] = folder

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _cadence = d.pop("cadence", UNSET)
        cadence: CdrExportCadence | Unset
        if isinstance(_cadence,  Unset):
            cadence = UNSET
        else:
            cadence = check_cdr_export_cadence(_cadence)




        description = d.pop("description", UNSET)

        active = d.pop("active", UNSET)

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_folder(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        folder = _parse_folder(d.pop("folder", UNSET))


        cdr_export = cls(
            cadence=cadence,
            description=description,
            active=active,
            brand=brand,
            folder=folder,
        )


        cdr_export.additional_properties = d
        return cdr_export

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
