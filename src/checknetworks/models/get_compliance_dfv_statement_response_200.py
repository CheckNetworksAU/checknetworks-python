from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.dfv_statement import DfvStatement





T = TypeVar("T", bound="GetComplianceDfvStatementResponse200")



@_attrs_define
class GetComplianceDfvStatementResponse200:
    """ 
        Attributes:
            result (DfvStatement): Your own domestic and family violence statement, under F2025L00664
                (ss16-18). Your end-user portal shows yours once it is published, and is
                not open to your end users until it and your complaints process are both
                published (`endUserAccess`). Approval by your most senior executive,
                confirming the three `commitments` and publishing all happen in the
                portal, at `portalUrl`.

                The wording, `channels` and `approval` are your latest text. Once the
                statement is published, a change waits until it is approved and published
                (`changesPending`), and `live` is what your end users see until then.
     """

    result: DfvStatement
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.dfv_statement import DfvStatement # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dfv_statement import DfvStatement # noqa: PLC0415
        d = dict(src_dict)
        result = DfvStatement.from_dict(d.pop("result"))




        get_compliance_dfv_statement_response_200 = cls(
            result=result,
        )


        get_compliance_dfv_statement_response_200.additional_properties = d
        return get_compliance_dfv_statement_response_200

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
