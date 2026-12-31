from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.voice_application import VoiceApplication





T = TypeVar("T", bound="RotateVoiceApplicationSecretResponse200")



@_attrs_define
class RotateVoiceApplicationSecretResponse200:
    """ 
        Attributes:
            result (VoiceApplication): A Voice API application: where we send the events of the calls it holds, and its
                settings. Numbers route to it by its `id`. Its signing secret is shown only when you create the application or
                rotate the secret.
            secret (str): The new signing secret, shown only in this response. Example: m3Xc8Hd5LpQ2sGv6....
     """

    result: VoiceApplication
    secret: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_application import VoiceApplication # noqa: PLC0415
        result = self.result.to_dict()

        secret = self.secret


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
            "secret": secret,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_application import VoiceApplication # noqa: PLC0415
        d = dict(src_dict)
        result = VoiceApplication.from_dict(d.pop("result"))




        secret = d.pop("secret")

        rotate_voice_application_secret_response_200 = cls(
            result=result,
            secret=secret,
        )


        rotate_voice_application_secret_response_200.additional_properties = d
        return rotate_voice_application_secret_response_200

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
