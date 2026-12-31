from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.upload_occupancy_document_body_document_type import check_upload_occupancy_document_body_document_type
from ..models.upload_occupancy_document_body_document_type import UploadOccupancyDocumentBodyDocumentType
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast
import datetime






T = TypeVar("T", bound="UploadOccupancyDocumentBody")



@_attrs_define
class UploadOccupancyDocumentBody:
    """ 
        Attributes:
            file (File): The document, or the first of a pair. A PDF, JPEG or PNG up to 10 MB.
            document_type (UploadOccupancyDocumentBodyDocumentType): Which accepted proof this is.
            occupancy_date (datetime.date): The date the document says occupancy starts. It may be in the future. Example:
                2027-02-01.
            name_on_document (str): The name the document is in. It must match the order. Example: Jane Citizen.
            supporting_file (File | Unset): The second document of a pair, a PDF, JPEG or PNG up to 10 MB. Required for a
                pair. A `422` with a `documentType` that stands alone.
     """

    file: File
    document_type: UploadOccupancyDocumentBodyDocumentType
    occupancy_date: datetime.date
    name_on_document: str
    supporting_file: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()


        document_type: str = self.document_type

        occupancy_date = self.occupancy_date.isoformat()

        name_on_document = self.name_on_document

        supporting_file: FileTypes | Unset = UNSET
        if not isinstance(self.supporting_file, Unset):
            supporting_file = self.supporting_file.to_tuple()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "file": file,
            "documentType": document_type,
            "occupancyDate": occupancy_date,
            "nameOnDocument": name_on_document,
        })
        if supporting_file is not UNSET:
            field_dict["supportingFile"] = supporting_file

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))



        files.append(("documentType", (None, str(self.document_type).encode(), "text/plain")))



        files.append(("occupancyDate", (None, self.occupancy_date.isoformat().encode(), "text/plain")))



        files.append(("nameOnDocument", (None, str(self.name_on_document).encode(), "text/plain")))



        if not isinstance(self.supporting_file, Unset):
            files.append(("supportingFile", self.supporting_file.to_tuple()))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(
             payload = BytesIO(d.pop("file"))
        )




        document_type = check_upload_occupancy_document_body_document_type(d.pop("documentType"))




        occupancy_date = datetime.date.fromisoformat(d.pop("occupancyDate"))




        name_on_document = d.pop("nameOnDocument")

        _supporting_file = d.pop("supportingFile", UNSET)
        supporting_file: File | Unset
        if isinstance(_supporting_file,  Unset):
            supporting_file = UNSET
        else:
            supporting_file = File(
             payload = BytesIO(_supporting_file)
        )




        upload_occupancy_document_body = cls(
            file=file,
            document_type=document_type,
            occupancy_date=occupancy_date,
            name_on_document=name_on_document,
            supporting_file=supporting_file,
        )


        upload_occupancy_document_body.additional_properties = d
        return upload_occupancy_document_body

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
