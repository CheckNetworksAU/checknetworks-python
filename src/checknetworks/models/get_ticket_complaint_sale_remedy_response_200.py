from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.ticket_sale_remedy import TicketSaleRemedy





T = TypeVar("T", bound="GetTicketComplaintSaleRemedyResponse200")



@_attrs_define
class GetTicketComplaintSaleRemedyResponse200:
    """ 
        Attributes:
            result (None | TicketSaleRemedy):
     """

    result: None | TicketSaleRemedy
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_sale_remedy import TicketSaleRemedy # noqa: PLC0415
        result: dict[str, Any] | None
        if isinstance(self.result, TicketSaleRemedy):
            result = self.result.to_dict()
        else:
            result = self.result


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_sale_remedy import TicketSaleRemedy # noqa: PLC0415
        d = dict(src_dict)
        def _parse_result(data: object) -> None | TicketSaleRemedy:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = TicketSaleRemedy.from_dict(data)



                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketSaleRemedy, data)

        result = _parse_result(d.pop("result"))


        get_ticket_complaint_sale_remedy_response_200 = cls(
            result=result,
        )


        get_ticket_complaint_sale_remedy_response_200.additional_properties = d
        return get_ticket_complaint_sale_remedy_response_200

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
