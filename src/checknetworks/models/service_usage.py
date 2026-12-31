from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_usage_service_type import check_service_usage_service_type
from ..models.service_usage_service_type import ServiceUsageServiceType
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.service_usage_calls_type_0 import ServiceUsageCallsType0
  from ..models.service_usage_data_type_0 import ServiceUsageDataType0
  from ..models.service_usage_fax_type_0 import ServiceUsageFaxType0
  from ..models.service_usage_sms_type_0 import ServiceUsageSmsType0





T = TypeVar("T", bound="ServiceUsage")



@_attrs_define
class ServiceUsage:
    """ One service's usage in the period and our charge to you for it, without GST. Each block (`calls`, `sms`, `fax`,
    `data`) is there for the kind of service that carries that usage, and null for any other. The charge fields are
    dollar strings. `totalChargeExGst` is `invoicedChargeExGst` plus `uninvoicedChargeExGst` plus
    `correctionChargeExGst`.

        Attributes:
            service_type (ServiceUsageServiceType): `trunk`, `residential_line` and `voice_application` carry calls.
                `number` carries the SMS sent from and received on one of your numbers. `sms_sender` carries the SMS sent from a
                sender ID or a number you do not hold with us, one row per sender for each end user that sent as it. `fax_plan`
                carries fax pages, and `data_service` data.
            service_ref (None | str): The service as its own routes name it: a trunk's or Residential Line's SIP username, a
                Voice API application's id, the number in E.164 format, the sender ID, the fax plan's id, or the data service's
                reference, as `GET /data/services/{ref}` takes it. Invoice lines name a service the same way. Null only for a
                trunk with no SIP username. Example: acme-trunk-01.
            external_ref (None | str): Your own reference on the trunk, Residential Line, number or data service. Null when
                you have set none, and for a sender ID. Example: CUST-1001.
            end_user (None | str): The end user the service is theirs, by its public number. Null for your own services.
                Example: 100042.
            from_ (datetime.date): The period's first day, as you asked for it.
            to (datetime.date): The period's last day, as you asked for it.
            calls (None | ServiceUsageCallsType0): The calls our invoice charges for: answered calls you made with a price
                above $0, and answered calls to your inbound numbers where we charge for them. Calls a plan includes are counted
                at $0, as the invoice lists them. Null for a service that carries no calls.
            sms (None | ServiceUsageSmsType0): The SMS sent from this number or sender ID, as billed: those that reached the
                network, not one of our own notices to you. Null for a service that carries no SMS.
            fax (None | ServiceUsageFaxType0): The pages sent on this fax plan. Its monthly charges are not usage and are
                not here. Null for a service that carries no fax.
            data (None | ServiceUsageDataType0): The data service's traffic, as `GET /data/services/{ref}/usage` adds it up.
                We report data usage and never charge for it, so its charge is always `0.00`. Null for a service that carries no
                data.
            total_charge_ex_gst (str): Our charge for the period's usage at today's prices. Store the total you billed your
                customer: when a later read gives a different total, bill or credit the difference. Example: 26.82.
            invoiced_charge_ex_gst (str): What our issued invoices billed for this usage. Example: 26.82.
            uninvoiced_charge_ex_gst (str): The usage no issued invoice has billed yet, at its price now. It can still
                change until it is invoiced. Example: 0.00.
            correction_charge_ex_gst (str): What calls re-rated after they were invoiced changed: negative when we credit
                you (a credit note), positive when we charge you more (a charge on a later invoice). `0.00` when nothing was re-
                rated. Example: 0.00.
            currency (str):  Example: AUD.
            provisional (bool): `true` while any of the figures can still change before they are invoiced: the period has
                not ended, some usage is not invoiced yet, or an SMS has no price yet. A call can still be re-rated after it is
                invoiced, so a `false` row can still change; watch `lastChangedAt`.
            last_changed_at (datetime.datetime | None): The latest time any usage behind this row was recorded, priced, re-
                rated or invoiced. A re-rate moves it, so ask with `changedSince` for the rows that changed since you last read
                them. Null when the service had no usage in the period. Example: 2026-11-02T03:15:00+00:00.
     """

    service_type: ServiceUsageServiceType
    service_ref: None | str
    external_ref: None | str
    end_user: None | str
    from_: datetime.date
    to: datetime.date
    calls: None | ServiceUsageCallsType0
    sms: None | ServiceUsageSmsType0
    fax: None | ServiceUsageFaxType0
    data: None | ServiceUsageDataType0
    total_charge_ex_gst: str
    invoiced_charge_ex_gst: str
    uninvoiced_charge_ex_gst: str
    correction_charge_ex_gst: str
    currency: str
    provisional: bool
    last_changed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_usage_calls_type_0 import ServiceUsageCallsType0 # noqa: PLC0415
        from ..models.service_usage_data_type_0 import ServiceUsageDataType0 # noqa: PLC0415
        from ..models.service_usage_fax_type_0 import ServiceUsageFaxType0 # noqa: PLC0415
        from ..models.service_usage_sms_type_0 import ServiceUsageSmsType0 # noqa: PLC0415
        service_type: str = self.service_type

        service_ref: None | str
        service_ref = self.service_ref

        external_ref: None | str
        external_ref = self.external_ref

        end_user: None | str
        end_user = self.end_user

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        calls: dict[str, Any] | None
        if isinstance(self.calls, ServiceUsageCallsType0):
            calls = self.calls.to_dict()
        else:
            calls = self.calls

        sms: dict[str, Any] | None
        if isinstance(self.sms, ServiceUsageSmsType0):
            sms = self.sms.to_dict()
        else:
            sms = self.sms

        fax: dict[str, Any] | None
        if isinstance(self.fax, ServiceUsageFaxType0):
            fax = self.fax.to_dict()
        else:
            fax = self.fax

        data: dict[str, Any] | None
        if isinstance(self.data, ServiceUsageDataType0):
            data = self.data.to_dict()
        else:
            data = self.data

        total_charge_ex_gst = self.total_charge_ex_gst

        invoiced_charge_ex_gst = self.invoiced_charge_ex_gst

        uninvoiced_charge_ex_gst = self.uninvoiced_charge_ex_gst

        correction_charge_ex_gst = self.correction_charge_ex_gst

        currency = self.currency

        provisional = self.provisional

        last_changed_at: None | str
        if isinstance(self.last_changed_at, datetime.datetime):
            last_changed_at = self.last_changed_at.isoformat()
        else:
            last_changed_at = self.last_changed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceRef": service_ref,
            "externalRef": external_ref,
            "endUser": end_user,
            "from": from_,
            "to": to,
            "calls": calls,
            "sms": sms,
            "fax": fax,
            "data": data,
            "totalChargeExGst": total_charge_ex_gst,
            "invoicedChargeExGst": invoiced_charge_ex_gst,
            "uninvoicedChargeExGst": uninvoiced_charge_ex_gst,
            "correctionChargeExGst": correction_charge_ex_gst,
            "currency": currency,
            "provisional": provisional,
            "lastChangedAt": last_changed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_usage_calls_type_0 import ServiceUsageCallsType0 # noqa: PLC0415
        from ..models.service_usage_data_type_0 import ServiceUsageDataType0 # noqa: PLC0415
        from ..models.service_usage_fax_type_0 import ServiceUsageFaxType0 # noqa: PLC0415
        from ..models.service_usage_sms_type_0 import ServiceUsageSmsType0 # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_service_usage_service_type(d.pop("serviceType"))




        def _parse_service_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_ref = _parse_service_ref(d.pop("serviceRef"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        def _parse_calls(data: object) -> None | ServiceUsageCallsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                calls_type_0 = ServiceUsageCallsType0.from_dict(data)



                return calls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceUsageCallsType0, data)

        calls = _parse_calls(d.pop("calls"))


        def _parse_sms(data: object) -> None | ServiceUsageSmsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sms_type_0 = ServiceUsageSmsType0.from_dict(data)



                return sms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceUsageSmsType0, data)

        sms = _parse_sms(d.pop("sms"))


        def _parse_fax(data: object) -> None | ServiceUsageFaxType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fax_type_0 = ServiceUsageFaxType0.from_dict(data)



                return fax_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceUsageFaxType0, data)

        fax = _parse_fax(d.pop("fax"))


        def _parse_data(data: object) -> None | ServiceUsageDataType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = ServiceUsageDataType0.from_dict(data)



                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceUsageDataType0, data)

        data = _parse_data(d.pop("data"))


        total_charge_ex_gst = d.pop("totalChargeExGst")

        invoiced_charge_ex_gst = d.pop("invoicedChargeExGst")

        uninvoiced_charge_ex_gst = d.pop("uninvoicedChargeExGst")

        correction_charge_ex_gst = d.pop("correctionChargeExGst")

        currency = d.pop("currency")

        provisional = d.pop("provisional")

        def _parse_last_changed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_changed_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_changed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_changed_at = _parse_last_changed_at(d.pop("lastChangedAt"))


        service_usage = cls(
            service_type=service_type,
            service_ref=service_ref,
            external_ref=external_ref,
            end_user=end_user,
            from_=from_,
            to=to,
            calls=calls,
            sms=sms,
            fax=fax,
            data=data,
            total_charge_ex_gst=total_charge_ex_gst,
            invoiced_charge_ex_gst=invoiced_charge_ex_gst,
            uninvoiced_charge_ex_gst=uninvoiced_charge_ex_gst,
            correction_charge_ex_gst=correction_charge_ex_gst,
            currency=currency,
            provisional=provisional,
            last_changed_at=last_changed_at,
        )


        service_usage.additional_properties = d
        return service_usage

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
