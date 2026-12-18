from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetRecordingDeliveryBodyS3")



@_attrs_define
class SetRecordingDeliveryBodyS3:
    """ Required when `kind` is `s3`.

        Attributes:
            endpoint (None | str | Unset): The provider's https endpoint; blank or absent for Amazon S3.
            region (None | str | Unset):
            bucket (str | Unset):
            prefix (None | str | Unset): The folder in the bucket.
            path_style (bool | Unset): Address the bucket path-style. It matters for Amazon S3 only: with an `endpoint`,
                every copy is sent path-style to that host, whatever this says.
            access_key_id (str | Unset):
            secret_access_key (str | Unset):
     """

    endpoint: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    bucket: str | Unset = UNSET
    prefix: None | str | Unset = UNSET
    path_style: bool | Unset = UNSET
    access_key_id: str | Unset = UNSET
    secret_access_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        bucket = self.bucket

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        path_style = self.path_style

        access_key_id = self.access_key_id

        secret_access_key = self.secret_access_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if region is not UNSET:
            field_dict["region"] = region
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if path_style is not UNSET:
            field_dict["pathStyle"] = path_style
        if access_key_id is not UNSET:
            field_dict["accessKeyId"] = access_key_id
        if secret_access_key is not UNSET:
            field_dict["secretAccessKey"] = secret_access_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))


        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))


        bucket = d.pop("bucket", UNSET)

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))


        path_style = d.pop("pathStyle", UNSET)

        access_key_id = d.pop("accessKeyId", UNSET)

        secret_access_key = d.pop("secretAccessKey", UNSET)

        set_recording_delivery_body_s3 = cls(
            endpoint=endpoint,
            region=region,
            bucket=bucket,
            prefix=prefix,
            path_style=path_style,
            access_key_id=access_key_id,
            secret_access_key=secret_access_key,
        )


        set_recording_delivery_body_s3.additional_properties = d
        return set_recording_delivery_body_s3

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
