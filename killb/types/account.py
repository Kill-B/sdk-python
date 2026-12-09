from typing import TypedDict, Optional, List, Union
from enum import Enum


class PSEAccountType(Enum):
    SAVINGS = "savings"
    CHECKING = "checking"


class DocumentType(Enum):
    PASSPORT = "PASSPORT"
    DRIVER_LICENSE = "DRIVER_LICENSE"
    NUIP = "NUIP"
    RFC = "RFC"
    SSN = "SSN"
    CURP = "CURP"
    CPF = "CPF"
    INE = "INE"
    IFE = "IFE"


class WalletCurrency(Enum):
    USDC = "USDC"
    USDT = "USDT"


class WalletNetwork(Enum):
    POLYGON = "POLYGON"


class SourceOfFunds(Enum):
    EMPLOYMENT = "EMPLOYMENT"
    SAVINGS = "SAVINGS"
    WINNINGS = "WINNINGS"
    MARITAL = "MARITAL"
    REAL_ESTATE = "REAL_ESTATE"
    TRUST = "TRUST"
    INVESTMENT = "INVESTMENT"
    OTHER = "OTHER"
    COMPANY = "COMPANY"
    COMPANY_CAPITAL = "COMPANY_CAPITAL"
    LOAN = "LOAN"
    PRIVATE_CAPITAL = "PRIVATE_CAPITAL"
    GRANT = "GRANT"


class AccountKycProfile(TypedDict):
    """KYC answers about a person account owner. Not allowed with companyName."""
    isPep: bool
    sourceOfFunds: SourceOfFunds


class PSEDocumentType(TypedDict, total=False):
    type: DocumentType
    number: str
    issuedCountryCode: str
    expeditionDate: str
    cic: Optional[str]
    identificadorCiudadano: Optional[str]
    ocr: Optional[str]
    numeroEmision: Optional[str]


class PSEAccount(TypedDict, total=False):
    firstName: str
    middleName: Optional[str]
    lastName: str
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: str
    phone: str
    accountNumber: str
    bankCode: str
    type: PSEAccountType
    countryCode: str
    document: PSEDocumentType


class PSEAccountUpdate(TypedDict, total=False):
    accountNumber: str
    bankCode: str
    type: PSEAccountType
    document: PSEDocumentType


class WalletAccount(TypedDict, total=False):
    firstName: str
    middleName: Optional[str]
    lastName: str
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: str
    phone: str
    document: PSEDocumentType
    currency: WalletCurrency
    network: WalletNetwork
    address: str
    countryCode: Optional[str]


class WalletAccountUpdate(TypedDict, total=False):
    document: PSEDocumentType
    currency: WalletCurrency
    network: WalletNetwork
    address: str

    
class SPEIAccount(TypedDict, total=False):
    firstName: str
    middleName: Optional[str]
    lastName: str
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: str
    phone: str
    document: PSEDocumentType
    clabe: str
    clabeType: Optional[str]
    bankCode: Optional[str]
    countryCode: str


class SPEIAccountUpdate(TypedDict, total=False):
    document: PSEDocumentType
    clabe: Optional[str]
    clabeType: Optional[str]


class AccountType(Enum):
    """The account types POST /accounts accepts."""
    PSE = "PSE"
    ACH = "ACH"
    ACH_HN = "ACH_HN"
    ACH_SV = "ACH_SV"
    ACH_NI = "ACH_NI"
    ACH_GT = "ACH_GT"
    ACH_PA = "ACH_PA"
    ACH_BO = "ACH_BO"
    WIRE = "WIRE"
    WALLET = "WALLET"
    COELSA = "COELSA"
    BREB = "BREB"
    SPEI = "SPEI"
    PIX = "PIX"
    CCI = "CCI"
    CUSTODIAL = "CUSTODIAL"
    TRANSFIYA = "TRANSFIYA"
    SWIFT = "SWIFT"
    SPI = "SPI"
    SPI_PY = "SPI_PY"
    SPI_DO = "SPI_DO"
    SINPE = "SINPE"


class CompanyUserDocument(TypedDict, total=False):
    type: str
    number: str
    issuedCountryCode: str


class PersonUserDocument(TypedDict, total=False):
    type: str
    number: str
    issuedCountryCode: str
    expeditionDate: Optional[str]
    cic: Optional[str]
    identificadorCiudadano: Optional[str]
    ocr: Optional[str]
    numeroEmision: Optional[str]


class Address(TypedDict, total=False):
    street1: str
    street2: Optional[str]
    city: str
    state: str
    zipCode: str
    countryCode: str


class WireAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    routingNumber: str
    bankName: str
    bankAddress: Address
    countryCode: str


class AchAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    bankName: str
    routingNumber: str
    accountNumber: str
    type: str
    countryCode: str


class AchHnAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    bankName: str
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class AchSvAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    bankName: str
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class AchNiAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    bankName: str
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class AchGtAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    bankName: str
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class AchPaAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class AchBoAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class TransfiyaAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    account: str
    type: str
    countryCode: str


class SwiftAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: Optional[str]
    phone: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankName: str
    swiftCode: str
    bankAddress: Address
    countryCode: str


class PixAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    phone: Optional[str]
    email: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    pixKeyType: str
    pixKey: str
    countryCode: str


class CciAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    phone: Optional[str]
    email: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    cci: str
    countryCode: str


class SinpeAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    phone: Optional[str]
    email: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankCode: str
    bankName: Optional[str]
    type: str
    countryCode: str


class SpiAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    phone: Optional[str]
    email: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class SpiPyAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    phone: Optional[str]
    email: Optional[str]
    document: Union[CompanyUserDocument, PersonUserDocument]
    accountNumber: str
    bankCode: str
    type: str
    countryCode: str


class SpiDoAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]
    email: str
    document: Union[CompanyUserDocument, PersonUserDocument]
    identifierType: str
    bankCode: str
    accountNumber: str
    type: Optional[str]
    phone: str
    alias: str
    countryCode: str


class BrebAccountData(TypedDict, total=False):
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    document: Optional[Union[CompanyUserDocument, PersonUserDocument]]
    aliasType: Optional[str]
    alias: str
    countryCode: Optional[str]
    nationality: Optional[str]
    kycProfile: Optional[AccountKycProfile]


AnyAccountData = Union[
    WalletAccount,
    PSEAccount,
    SPEIAccount,
    WireAccountData,
    AchAccountData,
    AchHnAccountData,
    AchSvAccountData,
    AchNiAccountData,
    AchGtAccountData,
    AchPaAccountData,
    AchBoAccountData,
    TransfiyaAccountData,
    SwiftAccountData,
    PixAccountData,
    CciAccountData,
    SinpeAccountData,
    SpiAccountData,
    SpiPyAccountData,
    SpiDoAccountData,
    BrebAccountData,
]


class AccountData(TypedDict, total=False):
    type: str
    userId: str
    data: AnyAccountData
    externalId: Optional[str]


class AccountUpdateData(TypedDict, total=False):
    type: str
    data: Union[SPEIAccountUpdate, WalletAccountUpdate, PSEAccountUpdate]


class AccountGetByQuery(TypedDict, total=False):
    ids: Optional[str]
    userId: Optional[str]
    type: Optional[str]
    accountNumber: Optional[str]
    routingNumber: Optional[str]
    address: Optional[str]
    clabe: Optional[str]
    cci: Optional[str]
    cvu: Optional[str]
    firstName: Optional[str]
    middleName: Optional[str]
    lastName: Optional[str]
    companyName: Optional[str]
    email: Optional[str]
    limit: Optional[int]
    page: Optional[int]


class AccountByQueryResponse(TypedDict, total=False):
    id: str
    userId: str
    type: str
    data: AnyAccountData
    createdAt: str
    updatedAt: str


class AccountGetByQueryResponse(TypedDict, total=False):
    totalPage: int
    accounts: List[AccountByQueryResponse]


class AccountCreateResponse(TypedDict, total=False):
    id: str
    userId: str
    type: str
    status: str
    data: AnyAccountData
    externalId: Optional[str]
    createdAt: str
    updatedAt: str
    complianceUrl: str