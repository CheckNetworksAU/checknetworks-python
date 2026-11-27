from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_retail_plan_body_mode import check_create_retail_plan_body_mode
from ..models.create_retail_plan_body_mode import CreateRetailPlanBodyMode
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.create_retail_plan_body_margin_type_0 import CreateRetailPlanBodyMarginType0





T = TypeVar("T", bound="CreateRetailPlanBody")



@_attrs_define
class CreateRetailPlanBody:
    """ 
        Attributes:
            name (str):  Example: Mobile Benefits.
            mode (CreateRetailPlanBodyMode):
            code (None | str | Unset): A code unique across all plans. Use letters, digits, underscore and hyphen. Leave it
                out, or send null, and we make one from your account number. Example: RETAIL-830100-MOB.
            base_card_id (None | Unset | UUID): The card to start from, by its `id` from List Base Cards. Required for
                `clone` and `margin`. Example: 7a2c9e41-5b3d-4f86-8e1a-2d6b9f0c4e73.
            margin (CreateRetailPlanBodyMarginType0 | None | Unset): The margin over the base card. Send it with `margin`
                mode only. `value` is then required.
     """

    name: str
    mode: CreateRetailPlanBodyMode
    code: None | str | Unset = UNSET
    base_card_id: None | Unset | UUID = UNSET
    margin: CreateRetailPlanBodyMarginType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_retail_plan_body_margin_type_0 import CreateRetailPlanBodyMarginType0 # noqa: PLC0415
        name = self.name

        mode: str = self.mode

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        base_card_id: None | str | Unset
        if isinstance(self.base_card_id, Unset):
            base_card_id = UNSET
        elif isinstance(self.base_card_id, UUID):
            base_card_id = str(self.base_card_id)
        else:
            base_card_id = self.base_card_id

        margin: dict[str, Any] | None | Unset
        if isinstance(self.margin, Unset):
            margin = UNSET
        elif isinstance(self.margin, CreateRetailPlanBodyMarginType0):
            margin = self.margin.to_dict()
        else:
            margin = self.margin


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "mode": mode,
        })
        if code is not UNSET:
            field_dict["code"] = code
        if base_card_id is not UNSET:
            field_dict["baseCardId"] = base_card_id
        if margin is not UNSET:
            field_dict["margin"] = margin

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_retail_plan_body_margin_type_0 import CreateRetailPlanBodyMarginType0 # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        mode = check_create_retail_plan_body_mode(d.pop("mode"))




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_base_card_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                base_card_id_type_0 = UUID(data)



                return base_card_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        base_card_id = _parse_base_card_id(d.pop("baseCardId", UNSET))


        def _parse_margin(data: object) -> CreateRetailPlanBodyMarginType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                margin_type_0 = CreateRetailPlanBodyMarginType0.from_dict(data)



                return margin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateRetailPlanBodyMarginType0 | None | Unset, data)

        margin = _parse_margin(d.pop("margin", UNSET))


        create_retail_plan_body = cls(
            name=name,
            mode=mode,
            code=code,
            base_card_id=base_card_id,
            margin=margin,
        )


        create_retail_plan_body.additional_properties = d
        return create_retail_plan_body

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
