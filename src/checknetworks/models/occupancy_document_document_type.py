from typing import Literal

OccupancyDocumentDocumentType = Literal['agentDocumentBondReceipt', 'agentDocumentRentReceipt', 'contractOfSale', 'lease', 'occupantDeclarationUtilityBill', 'ownerDeclarationBondReceipt', 'ownerDeclarationRentReceipt', 'rentalAgreement']

OCCUPANCY_DOCUMENT_DOCUMENT_TYPE_VALUES: set[OccupancyDocumentDocumentType] = { 'agentDocumentBondReceipt', 'agentDocumentRentReceipt', 'contractOfSale', 'lease', 'occupantDeclarationUtilityBill', 'ownerDeclarationBondReceipt', 'ownerDeclarationRentReceipt', 'rentalAgreement',  }

def check_occupancy_document_document_type(value: str) -> OccupancyDocumentDocumentType:
    if value in OCCUPANCY_DOCUMENT_DOCUMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OCCUPANCY_DOCUMENT_DOCUMENT_TYPE_VALUES!r}")
