from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast






T = TypeVar("T", bound="SendFaxBody")



@_attrs_define
class SendFaxBody:
    """ 
        Attributes:
            from_ (str): One of your numbers on a fax plan. Example: 61299999999.
            to (list[str]): The numbers to fax, as `to[]`.
            documents (list[File]): PDF or TIFF files, as `documents[]`, each at most 10 MB.
            subject (str | Unset): For the cover page.
            note (str | Unset): For the cover page.
            reply_email (str | Unset): Shown on the cover page as who the fax is from, and sent the result by email. Leave
                it out for no result email.
     """

    from_: str
    to: list[str]
    documents: list[File]
    subject: str | Unset = UNSET
    note: str | Unset = UNSET
    reply_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to



        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_tuple()

            documents.append(documents_item)



        subject = self.subject

        note = self.note

        reply_email = self.reply_email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "to": to,
            "documents": documents,
        })
        if subject is not UNSET:
            field_dict["subject"] = subject
        if note is not UNSET:
            field_dict["note"] = note
        if reply_email is not UNSET:
            field_dict["replyEmail"] = reply_email

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("from", (None, str(self.from_).encode(), "text/plain")))



        for to_item_element in self.to:
            files.append(("to", (None, str(to_item_element).encode(), "text/plain")))




        for documents_item_element in self.documents:
            files.append(("documents", documents_item_element.to_tuple()))




        if not isinstance(self.subject, Unset):
            files.append(("subject", (None, str(self.subject).encode(), "text/plain")))



        if not isinstance(self.note, Unset):
            files.append(("note", (None, str(self.note).encode(), "text/plain")))



        if not isinstance(self.reply_email, Unset):
            files.append(("replyEmail", (None, str(self.reply_email).encode(), "text/plain")))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        to = cast(list[str], d.pop("to"))


        documents = []
        _documents = d.pop("documents")
        for documents_item_data in (_documents):
            documents_item = File(
                 payload = BytesIO(documents_item_data)
            )



            documents.append(documents_item)


        subject = d.pop("subject", UNSET)

        note = d.pop("note", UNSET)

        reply_email = d.pop("replyEmail", UNSET)

        send_fax_body = cls(
            from_=from_,
            to=to,
            documents=documents,
            subject=subject,
            note=note,
            reply_email=reply_email,
        )


        send_fax_body.additional_properties = d
        return send_fax_body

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
