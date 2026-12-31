from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.nwas_product_order_request_from_port_id import check_nwas_product_order_request_from_port_id
from ..models.nwas_product_order_request_from_port_id import NwasProductOrderRequestFromPortId
from ..models.nwas_product_order_request_installation_workforce import check_nwas_product_order_request_installation_workforce
from ..models.nwas_product_order_request_installation_workforce import NwasProductOrderRequestInstallationWorkforce
from ..models.nwas_product_order_request_overlap_period import check_nwas_product_order_request_overlap_period
from ..models.nwas_product_order_request_overlap_period import NwasProductOrderRequestOverlapPeriod
from ..models.nwas_product_order_request_transfer_type import check_nwas_product_order_request_transfer_type
from ..models.nwas_product_order_request_transfer_type import NwasProductOrderRequestTransferType
from ..models.nwas_product_order_request_unid_port_id_type_1 import check_nwas_product_order_request_unid_port_id_type_1
from ..models.nwas_product_order_request_unid_port_id_type_1 import NwasProductOrderRequestUnidPortIdType1
from ..models.nwas_product_order_request_unid_port_id_type_2_type_1 import check_nwas_product_order_request_unid_port_id_type_2_type_1
from ..models.nwas_product_order_request_unid_port_id_type_2_type_1 import NwasProductOrderRequestUnidPortIdType2Type1
from ..models.nwas_product_order_request_unid_port_id_type_3_type_1 import check_nwas_product_order_request_unid_port_id_type_3_type_1
from ..models.nwas_product_order_request_unid_port_id_type_3_type_1 import NwasProductOrderRequestUnidPortIdType3Type1
from ..models.nwas_product_order_request_vlan_mode import check_nwas_product_order_request_vlan_mode
from ..models.nwas_product_order_request_vlan_mode import NwasProductOrderRequestVlanMode
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="NwasProductOrderRequest")



@_attrs_define
class NwasProductOrderRequest:
    """ 
        Attributes:
            loc_id (str): The NBN Location ID for the premises the order is for.
            bandwidth_product_sku (str): The product SKU of the Bandwidth Product you are ordering. It decides which Service
                Layer (Layer 2 or Layer 3) the order can be provisioned with.
                Find the options for the Location (LOC #) with the Product Qualification > Eligible Bandwidth Products API.
            order_reference (str): Your reference number for this order. It can be up to 35 characters. Use only letters
                ("a-Z"), numbers ("0-9"), underscores ("_"), hyphens ("-") and periods (".").

                EXAMPLES:
                 - "New.Foo_BAR-2020-09-20"
                 - "ExampleCompanyName"
                 - "JaneCitizen-123456"
                 - "Reseller.EndUser.123456"
            ntd_id (str): The Reference Number of the Network Termination Device (NTD) to place the order against.
                Specify "NEW" in this field to order against a new NTD.
            informed_consent (bool): Confirms that the End User has given Informed Consent for this order to be placed.
            restoration_sla_sku (str | Unset): (Optional) The product SKU of the Service Restoration SLA. It sets how
                quickly nbn responds if an issue affects the service, depending on the SLA Region.
                If you leave it out, we apply the Standard SLA ("NBN-SLA-TC4-STD").
                Response times are Business Hours unless you pick a (24/7) SLA. Enhanced or Premium SLAs may cost extra each
                month.
                A bundled SLA product SKU is accepted only with an eligible Bandwidth Product SKU.
                Find the options for the Location (LOC #) with the Product Qualification > Eligible Restoration SLA Products
                API.
            end_user_ref (str | Unset): Not accepted. Sending this field returns 422. The platform assigns the End User, and
                this API has no End User (Party) records.
                It is the Reference (EUP #) of the End User to associate the Order with.

                EXAMPLES:
                 - "EUP000000000000"
            priority_assist (bool | Unset): (Optional) Whether Priority Assistance is required. It defaults to "false".
                Send "true" only where the end user is eligible for a Downstream Priority Assistance Service under NBN Co's
                Wholesale Broadband Agreement.
                We accept "true" only for a customer on our Priority Assistance register. That is the end user named in
                `endUser`. If you name none, it is the account or your own end user, never another end user's. Otherwise we
                refuse the order with a 422 on `priorityAssist` before anything is drafted. Default: False.
            end_user (str | Unset): (Optional) The number of the end user the order is for, as `POST /data/orders` takes it.
                This is ours, not the carrier's `endUserRef`. The order and its service are that end user's.
                With `priorityAssist` true, that end user's registration is the one that counts. An end user that is not this
                account's is refused with a 422 on `priorityAssist`, or on `endUser` when the flag is not set.
            appointment_id (str | Unset): (Conditional) The nbn Appointment ID to attach to this order.
                You need an Appointment with Demand Type "Standard Install"
                when `ntdId` is "NEW". A technician attends to install the NTD
                and antenna. Taking a port on an NTD that is already installed
                needs no appointment.
            unid_port_id (None | NwasProductOrderRequestUnidPortIdType1 | NwasProductOrderRequestUnidPortIdType2Type1 |
                NwasProductOrderRequestUnidPortIdType3Type1 | Unset): (Conditional) The Port ID for the UNI-D Resource. Send it
                for Service Transfers, or when you want an exact port.
                If you leave it out or send `null`, nbn assigns the next available port.
            transfer_type (NwasProductOrderRequestTransferType | Unset): (Conditional) The Service Transfer type. It applies
                to Service
                Transfers only, and they must send it.
                 - "Service Transfer" - transfer an existing nbn service from another provider to you.
                 - "Service Transfer Reversal" - recover an existing service that was incorrectly transferred away from you.
                 - "Connect Outstanding" - connect a new service over a line that still has an existing active service not
                controlled by the End User.  This needs time to legally cancel the existing service.
            occupancy_document_id (UUID | Unset): (Conditional, ours) Required on a Connect Outstanding: the `id` of a proof
                of occupancy you uploaded with `POST /data/occupancy-documents`. An order without one is a 422. It is evidence
                that the End User occupies the premises. We keep it with the order, and only that order may use it. A retry with
                the same `orderReference` may name it again. A document from another account, or one another order used, is a
                422. So is an order that would connect before the document's `occupancyDate`: the day is your booked
                appointment's, else today.
            occupancy_confirmed (bool | Unset): (Conditional, ours) Required with `occupancyDocumentId`, and must be true:
                you confirm that the name and address on the document match this order.
            service_ref (str | Unset): (Conditional) The Service ID (AVC #) for a Service Transfer. It applies to Service
                Transfers only, and they must send it.
                Check the AVC # against the CPI # or NTD + UNI Port first, with the SQ Single Site API.
            customer_authority_date (datetime.date | datetime.datetime | Unset): (Conditional) The date the Customer
                authorised this order, as `YYYY-MM-DD`. We read a date-time as its date. It must be within the last 45 calendar
                days.
                It applies to Service Transfers only. Send it when `transferType` is "Service Transfer" or "Connect
                Outstanding".
            transfer_information_given (bool | Unset): (Conditional, ours) Must be `true` with `transferType`: you have
                given the end customer the information about the transfer that the industry codes require: the request is
                checked first; their service continues until it moves, and may be interrupted or change; a phone service on it
                is cancelled, and its numbers may be quarantined; open faults are closed; whether anyone needs access to the
                premises; no battery backup is offered; not to have an older service disconnected until the NBN service works;
                their current provider may charge them; what happens when the last occupant's service is still at the address,
                and the proofs of occupancy accepted; how long it takes, and how they will know it is done; and who to contact.
            transfer_authority (TransferAuthority | Unset): Who authorised a transfer, and how you checked them. The
                Telecommunications Consumer Protections Code has this record kept for at least two years, so we keep it with the
                order. It is never sent to the carrier. Do not send ID document numbers.
            overlap_period (NwasProductOrderRequestOverlapPeriod | Unset): (Optional) The overlap period for Service
                Transfers.
                Use it when you move a service to a new UNI-D Port. It is the number of hours after Order Completion during
                which the service is active on both the old and new ports. Update the End User's infrastructure in that time.
                It applies to Service Transfers only.
            from_port_id (NwasProductOrderRequestFromPortId | Unset): (Conditional) The UNI-D Port ID of the existing
                service. Send the new Port ID as `unidPortId`.
                It applies to Service Transfers only. It is required when `overlapPeriod` is "4".
            installation_workforce (NwasProductOrderRequestInstallationWorkforce | Unset): (Conditional) Who installs the
                NTD and/or antenna device. It
                applies only when `ntdId` is "NEW", as an installed NTD needs no
                installation.

                It defaults to "NBN Co Install".
            vlan_mode (NwasProductOrderRequestVlanMode | Unset): (Optional) The VLAN Mode decides which Product Template is
                used for this connection.
                Send it only when you need it. If you leave it out, we use "Default-Mapped".
                It is mainly for moving existing "Tagged" PPPoE services over without changing the client CPE configuration.
                You cannot change it with a Modify Order. To change it, cancel the service and order it again. That can bring
                the service down for 24 to 48 hours.
            uni_vlan_id (int | Unset): (Conditional) The UNI VLAN ID # that tags the service traffic.
                Send it when `vlanMode` is "Tagged".
                It must be between 1 and 4094.
     """

    loc_id: str
    bandwidth_product_sku: str
    order_reference: str
    ntd_id: str
    informed_consent: bool
    restoration_sla_sku: str | Unset = UNSET
    end_user_ref: str | Unset = UNSET
    priority_assist: bool | Unset = False
    end_user: str | Unset = UNSET
    appointment_id: str | Unset = UNSET
    unid_port_id: None | NwasProductOrderRequestUnidPortIdType1 | NwasProductOrderRequestUnidPortIdType2Type1 | NwasProductOrderRequestUnidPortIdType3Type1 | Unset = UNSET
    transfer_type: NwasProductOrderRequestTransferType | Unset = UNSET
    occupancy_document_id: UUID | Unset = UNSET
    occupancy_confirmed: bool | Unset = UNSET
    service_ref: str | Unset = UNSET
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET
    transfer_information_given: bool | Unset = UNSET
    transfer_authority: TransferAuthority | Unset = UNSET
    overlap_period: NwasProductOrderRequestOverlapPeriod | Unset = UNSET
    from_port_id: NwasProductOrderRequestFromPortId | Unset = UNSET
    installation_workforce: NwasProductOrderRequestInstallationWorkforce | Unset = UNSET
    vlan_mode: NwasProductOrderRequestVlanMode | Unset = UNSET
    uni_vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        loc_id = self.loc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        order_reference = self.order_reference

        ntd_id = self.ntd_id

        informed_consent = self.informed_consent

        restoration_sla_sku = self.restoration_sla_sku

        end_user_ref = self.end_user_ref

        priority_assist = self.priority_assist

        end_user = self.end_user

        appointment_id = self.appointment_id

        unid_port_id: None | str | Unset
        if isinstance(self.unid_port_id, Unset):
            unid_port_id = UNSET
        elif isinstance(self.unid_port_id, str):
            unid_port_id = self.unid_port_id
        elif isinstance(self.unid_port_id, str):
            unid_port_id = self.unid_port_id
        elif isinstance(self.unid_port_id, str):
            unid_port_id = self.unid_port_id
        else:
            unid_port_id = self.unid_port_id

        transfer_type: str | Unset = UNSET
        if not isinstance(self.transfer_type, Unset):
            transfer_type = self.transfer_type


        occupancy_document_id: str | Unset = UNSET
        if not isinstance(self.occupancy_document_id, Unset):
            occupancy_document_id = str(self.occupancy_document_id)

        occupancy_confirmed = self.occupancy_confirmed

        service_ref = self.service_ref

        customer_authority_date: str | Unset
        if isinstance(self.customer_authority_date, Unset):
            customer_authority_date = UNSET
        elif isinstance(self.customer_authority_date, datetime.date):
            customer_authority_date = self.customer_authority_date.isoformat()
        else:
            customer_authority_date = self.customer_authority_date.isoformat()


        transfer_information_given = self.transfer_information_given

        transfer_authority: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer_authority, Unset):
            transfer_authority = self.transfer_authority.to_dict()

        overlap_period: str | Unset = UNSET
        if not isinstance(self.overlap_period, Unset):
            overlap_period = self.overlap_period


        from_port_id: str | Unset = UNSET
        if not isinstance(self.from_port_id, Unset):
            from_port_id = self.from_port_id


        installation_workforce: str | Unset = UNSET
        if not isinstance(self.installation_workforce, Unset):
            installation_workforce = self.installation_workforce


        vlan_mode: str | Unset = UNSET
        if not isinstance(self.vlan_mode, Unset):
            vlan_mode = self.vlan_mode


        uni_vlan_id = self.uni_vlan_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "bandwidthProductSku": bandwidth_product_sku,
            "orderReference": order_reference,
            "ntdId": ntd_id,
            "informedConsent": informed_consent,
        })
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if end_user_ref is not UNSET:
            field_dict["endUserRef"] = end_user_ref
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if unid_port_id is not UNSET:
            field_dict["unidPortId"] = unid_port_id
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if occupancy_document_id is not UNSET:
            field_dict["occupancyDocumentId"] = occupancy_document_id
        if occupancy_confirmed is not UNSET:
            field_dict["occupancyConfirmed"] = occupancy_confirmed
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if transfer_information_given is not UNSET:
            field_dict["transferInformationGiven"] = transfer_information_given
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority
        if overlap_period is not UNSET:
            field_dict["overlapPeriod"] = overlap_period
        if from_port_id is not UNSET:
            field_dict["fromPortId"] = from_port_id
        if installation_workforce is not UNSET:
            field_dict["installationWorkforce"] = installation_workforce
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if uni_vlan_id is not UNSET:
            field_dict["uniVlanId"] = uni_vlan_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        loc_id = d.pop("locId")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        order_reference = d.pop("orderReference")

        ntd_id = d.pop("ntdId")

        informed_consent = d.pop("informedConsent")

        restoration_sla_sku = d.pop("restorationSlaSku", UNSET)

        end_user_ref = d.pop("endUserRef", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        end_user = d.pop("endUser", UNSET)

        appointment_id = d.pop("appointmentId", UNSET)

        def _parse_unid_port_id(data: object) -> None | NwasProductOrderRequestUnidPortIdType1 | NwasProductOrderRequestUnidPortIdType2Type1 | NwasProductOrderRequestUnidPortIdType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unid_port_id_type_1 = check_nwas_product_order_request_unid_port_id_type_1(data)



                return unid_port_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unid_port_id_type_2_type_1 = check_nwas_product_order_request_unid_port_id_type_2_type_1(data)



                return unid_port_id_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unid_port_id_type_3_type_1 = check_nwas_product_order_request_unid_port_id_type_3_type_1(data)



                return unid_port_id_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NwasProductOrderRequestUnidPortIdType1 | NwasProductOrderRequestUnidPortIdType2Type1 | NwasProductOrderRequestUnidPortIdType3Type1 | Unset, data)

        unid_port_id = _parse_unid_port_id(d.pop("unidPortId", UNSET))


        _transfer_type = d.pop("transferType", UNSET)
        transfer_type: NwasProductOrderRequestTransferType | Unset
        if isinstance(_transfer_type,  Unset):
            transfer_type = UNSET
        else:
            transfer_type = check_nwas_product_order_request_transfer_type(_transfer_type)




        _occupancy_document_id = d.pop("occupancyDocumentId", UNSET)
        occupancy_document_id: UUID | Unset
        if isinstance(_occupancy_document_id,  Unset):
            occupancy_document_id = UNSET
        else:
            occupancy_document_id = UUID(_occupancy_document_id)




        occupancy_confirmed = d.pop("occupancyConfirmed", UNSET)

        service_ref = d.pop("serviceRef", UNSET)

        def _parse_customer_authority_date(data: object) -> datetime.date | datetime.datetime | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_authority_date_type_0 = datetime.date.fromisoformat(data)



                return customer_authority_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            customer_authority_date_type_1 = datetime.datetime.fromisoformat(data)



            return customer_authority_date_type_1

        customer_authority_date = _parse_customer_authority_date(d.pop("customerAuthorityDate", UNSET))


        transfer_information_given = d.pop("transferInformationGiven", UNSET)

        _transfer_authority = d.pop("transferAuthority", UNSET)
        transfer_authority: TransferAuthority | Unset
        if isinstance(_transfer_authority,  Unset):
            transfer_authority = UNSET
        else:
            transfer_authority = TransferAuthority.from_dict(_transfer_authority)




        _overlap_period = d.pop("overlapPeriod", UNSET)
        overlap_period: NwasProductOrderRequestOverlapPeriod | Unset
        if isinstance(_overlap_period,  Unset):
            overlap_period = UNSET
        else:
            overlap_period = check_nwas_product_order_request_overlap_period(_overlap_period)




        _from_port_id = d.pop("fromPortId", UNSET)
        from_port_id: NwasProductOrderRequestFromPortId | Unset
        if isinstance(_from_port_id,  Unset):
            from_port_id = UNSET
        else:
            from_port_id = check_nwas_product_order_request_from_port_id(_from_port_id)




        _installation_workforce = d.pop("installationWorkforce", UNSET)
        installation_workforce: NwasProductOrderRequestInstallationWorkforce | Unset
        if isinstance(_installation_workforce,  Unset):
            installation_workforce = UNSET
        else:
            installation_workforce = check_nwas_product_order_request_installation_workforce(_installation_workforce)




        _vlan_mode = d.pop("vlanMode", UNSET)
        vlan_mode: NwasProductOrderRequestVlanMode | Unset
        if isinstance(_vlan_mode,  Unset):
            vlan_mode = UNSET
        else:
            vlan_mode = check_nwas_product_order_request_vlan_mode(_vlan_mode)




        uni_vlan_id = d.pop("uniVlanId", UNSET)

        nwas_product_order_request = cls(
            loc_id=loc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_reference=order_reference,
            ntd_id=ntd_id,
            informed_consent=informed_consent,
            restoration_sla_sku=restoration_sla_sku,
            end_user_ref=end_user_ref,
            priority_assist=priority_assist,
            end_user=end_user,
            appointment_id=appointment_id,
            unid_port_id=unid_port_id,
            transfer_type=transfer_type,
            occupancy_document_id=occupancy_document_id,
            occupancy_confirmed=occupancy_confirmed,
            service_ref=service_ref,
            customer_authority_date=customer_authority_date,
            transfer_information_given=transfer_information_given,
            transfer_authority=transfer_authority,
            overlap_period=overlap_period,
            from_port_id=from_port_id,
            installation_workforce=installation_workforce,
            vlan_mode=vlan_mode,
            uni_vlan_id=uni_vlan_id,
        )


        nwas_product_order_request.additional_properties = d
        return nwas_product_order_request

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
