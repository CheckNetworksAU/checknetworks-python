from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_account_report_response_200_result_kpis_item import GetAccountReportResponse200ResultKpisItem
  from ..models.get_account_report_response_200_result_sections_item import GetAccountReportResponse200ResultSectionsItem





T = TypeVar("T", bound="GetAccountReportResponse200Result")



@_attrs_define
class GetAccountReportResponse200Result:
    """ 
        Attributes:
            key (str):  Example: usage.
            label (str):  Example: Usage Summary.
            title (str):
            subtitle (str): The period or as-at date the report covers.
            from_ (datetime.date | None): The window's first day. `null` for a report that is as at now.
            to (datetime.date | None):
            as_at (datetime.date | None): The day `aged_receivables` is as at. `null` for every other report.
            currency (str):  Example: AUD.
            kpis (list[GetAccountReportResponse200ResultKpisItem]):
            sections (list[GetAccountReportResponse200ResultSectionsItem]):
            columns (list[str]):
            money_columns (list[int]):
            rows (list[list[float | None | str]]):
            estimate_rows (list[int]): Indexes into `rows` of the rows that are an estimate, not invoiced figures.
     """

    key: str
    label: str
    title: str
    subtitle: str
    from_: datetime.date | None
    to: datetime.date | None
    as_at: datetime.date | None
    currency: str
    kpis: list[GetAccountReportResponse200ResultKpisItem]
    sections: list[GetAccountReportResponse200ResultSectionsItem]
    columns: list[str]
    money_columns: list[int]
    rows: list[list[float | None | str]]
    estimate_rows: list[int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_report_response_200_result_kpis_item import GetAccountReportResponse200ResultKpisItem # noqa: PLC0415
        from ..models.get_account_report_response_200_result_sections_item import GetAccountReportResponse200ResultSectionsItem # noqa: PLC0415
        key = self.key

        label = self.label

        title = self.title

        subtitle = self.subtitle

        from_: None | str
        if isinstance(self.from_, datetime.date):
            from_ = self.from_.isoformat()
        else:
            from_ = self.from_

        to: None | str
        if isinstance(self.to, datetime.date):
            to = self.to.isoformat()
        else:
            to = self.to

        as_at: None | str
        if isinstance(self.as_at, datetime.date):
            as_at = self.as_at.isoformat()
        else:
            as_at = self.as_at

        currency = self.currency

        kpis = []
        for kpis_item_data in self.kpis:
            kpis_item = kpis_item_data.to_dict()
            kpis.append(kpis_item)



        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)



        columns = self.columns



        money_columns = self.money_columns



        rows = []
        for rows_item_data in self.rows:
            rows_item = []
            for rows_item_item_data in rows_item_data:
                rows_item_item: float | None | str
                rows_item_item = rows_item_item_data
                rows_item.append(rows_item_item)


            rows.append(rows_item)



        estimate_rows = self.estimate_rows




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "label": label,
            "title": title,
            "subtitle": subtitle,
            "from": from_,
            "to": to,
            "asAt": as_at,
            "currency": currency,
            "kpis": kpis,
            "sections": sections,
            "columns": columns,
            "moneyColumns": money_columns,
            "rows": rows,
            "estimateRows": estimate_rows,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_report_response_200_result_kpis_item import GetAccountReportResponse200ResultKpisItem # noqa: PLC0415
        from ..models.get_account_report_response_200_result_sections_item import GetAccountReportResponse200ResultSectionsItem # noqa: PLC0415
        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        title = d.pop("title")

        subtitle = d.pop("subtitle")

        def _parse_from_(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_0 = datetime.date.fromisoformat(data)



                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        from_ = _parse_from_(d.pop("from"))


        def _parse_to(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_type_0 = datetime.date.fromisoformat(data)



                return to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        to = _parse_to(d.pop("to"))


        def _parse_as_at(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                as_at_type_0 = datetime.date.fromisoformat(data)



                return as_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        as_at = _parse_as_at(d.pop("asAt"))


        currency = d.pop("currency")

        kpis = []
        _kpis = d.pop("kpis")
        for kpis_item_data in (_kpis):
            kpis_item = GetAccountReportResponse200ResultKpisItem.from_dict(kpis_item_data)



            kpis.append(kpis_item)


        sections = []
        _sections = d.pop("sections")
        for sections_item_data in (_sections):
            sections_item = GetAccountReportResponse200ResultSectionsItem.from_dict(sections_item_data)



            sections.append(sections_item)


        columns = cast(list[str], d.pop("columns"))


        money_columns = cast(list[int], d.pop("moneyColumns"))


        rows = []
        _rows = d.pop("rows")
        for rows_item_data in (_rows):
            rows_item = []
            _rows_item = rows_item_data
            for rows_item_item_data in (_rows_item):
                def _parse_rows_item_item(data: object) -> float | None | str:
                    if data is None:
                        return data
                    return cast(float | None | str, data)

                rows_item_item = _parse_rows_item_item(rows_item_item_data)

                rows_item.append(rows_item_item)

            rows.append(rows_item)


        estimate_rows = cast(list[int], d.pop("estimateRows"))


        get_account_report_response_200_result = cls(
            key=key,
            label=label,
            title=title,
            subtitle=subtitle,
            from_=from_,
            to=to,
            as_at=as_at,
            currency=currency,
            kpis=kpis,
            sections=sections,
            columns=columns,
            money_columns=money_columns,
            rows=rows,
            estimate_rows=estimate_rows,
        )


        get_account_report_response_200_result.additional_properties = d
        return get_account_report_response_200_result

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
