from typing import List, Optional

from killb._helpers import encode_id, with_query

from killb.types.account import (AccountData, AccountCreateResponse, AccountUpdateData, AccountGetByQuery,
                                 AccountGetByQueryResponse)
from killb.api_requests import ApiRequests


class Account:
    """
        A class to interact with the Account endpoints of the KillB API.

        Attributes
        ----------
        api_requests : APIRequests
            An instance of the APIRequests class to handle API requests.

        Methods
        -------
        create(data: AccountData) -> AccountCreateResponse:
            Creates a new account.
        update(account_id: str, data: AccountUpdateData) -> AccountCreateResponse:
            Updates an existing account.
        get_by_id(account_id: str) -> AccountCreateResponse:
            Retrieves an account by its ID.
        get_by_user(user_id: str) -> AccountCreateResponse:
            Retrieves accounts associated with a user ID.
    """
    def __init__(self, api_requests: ApiRequests):
        """
            Constructs all the necessary attributes for the Account object.

            Parameters
            ----------
            api_requests : APIRequests
                An instance of the APIRequests class to handle API requests.
        """
        self.api_requests = api_requests

    def create(self, data: AccountData) -> AccountCreateResponse:
        """
            Creates a new account.

            Parameters
            ----------
            data : AccountData
                The account creation data. The structure depends on the account type.
                The owner is a person (firstName and lastName) or a company (companyName),
                never both. Person owners may also send nationality (ISO 3166-1 alpha-2)
                and kycProfile (isPep, sourceOfFunds).

                - For a PSE account:
                    {
                        "type": "pse",
                        "userId": "user-id-123",
                        "data": {
                            "firstName": "John",
                            "middleName": "A",
                            "lastName": "Doe",
                            "nationality": "CO",
                            "kycProfile": {
                                "isPep": False,
                                "sourceOfFunds": "EMPLOYMENT"
                            },
                            "email": "john.doe@example.com",
                            "phone": "1234567890",
                            "accountNumber": "123456789",
                            "bankCode": "001",
                            "type": "savings",
                            "countryCode": "US",
                            "document": {
                                "type": "PASSPORT",
                                "number": "A1234567",
                                "issuedCountryCode": "US",
                                "expeditionDate": "2020-01-01"
                            }
                        },
                        "externalId": "external-id-123"
                    }

                - For a Wallet account:
                    {
                        "type": "wallet",
                        "userId": "user-id-456",
                        "data": {
                            "firstName": "John",
                            "middleName": "A",
                            "lastName": "Doe",
                            "email": "john.doe@example.com",
                            "phone": "1234567890",
                            "document": {
                                "type": "PASSPORT",
                                "number": "A1234567",
                                "issuedCountryCode": "US",
                                "expeditionDate": "2020-01-01"
                            },
                            "currency": "USDC",
                            "network": "POLYGON",
                            "address": "0x123456789abcdef"
                        },
                        "externalId": "external-id-456"
                    }

                - For a SPEI account:
                    {
                        "type": "spei",
                        "userId": "user-id-789",
                        "data": {
                            "firstName": "John",
                            "middleName": "A",
                            "lastName": "Doe",
                            "email": "john.doe@example.com",
                            "phone": "1234567890",
                            "document": {
                                "type": "PASSPORT",
                                "number": "A1234567",
                                "issuedCountryCode": "US",
                                "expeditionDate": "2020-01-01"
                            },
                            "clabe": "123456789012345678",
                            "clabeType": "type",
                            "bankCode": "001",
                            "countryCode": "US"
                        },
                        "externalId": "external-id-789"
                    }

            Returns
            -------
            AccountCreateResponse
                The response from the API as a dictionary.
        """
        return self.api_requests.request(method="POST", endpoint="accounts", json=data)

    def update(self, account_id: str, data: AccountUpdateData) -> AccountCreateResponse:
        """
            Updates an existing account.

            Parameters
            ----------
            account_id : str
                The ID of the account to update.
            data : Union[PSEAccountUpdate, WalletAccountUpdate, SPEIAccountUpdate]
                The updated account data.

            Returns
            -------
            AccountCreateResponse
                The response from the API as a dictionary.
        """
        return self.api_requests.request(method="PATCH", endpoint=f"accounts/{account_id}", json=data)

    def get_by_id(self, account_id: str) -> AccountCreateResponse:
        """
            Retrieves an account by its ID.

            Parameters
            ----------
            account_id : str
                The ID of the account to retrieve.

            Returns
            -------
            AccountCreateResponse
                The response from the API as a dictionary.
        """
        return self.api_requests.request(method="GET", endpoint=f"accounts/{account_id}")

    def get_by_user(self, user_id: str) -> List[AccountCreateResponse]:
        """
            Retrieves accounts associated with a user ID.

            Parameters
            ----------
            user_id : str
                The ID of the user whose accounts are to be retrieved.

            Returns
            -------
            List[AccountCreateResponse]
                The user's accounts, as a list of dictionaries.
        """
        return self.api_requests.request(method="GET", endpoint=f"accounts/userId/{user_id}")

    def list(self, query: Optional[AccountGetByQuery] = None) -> AccountGetByQueryResponse:
        """
            Lists accounts, filtered by user, type, account fields, limit and page.

            Example
            -------
            >>> client.Account.list({"userId": "1f0c6a4e-b2d3-4e5f-a6b7-c8d9eafbfc1d", "type": "BREB"})
        """
        return self.api_requests.request(method="GET", endpoint=with_query("accounts", query))

    def delete(self, account_id: str) -> None:
        """
            Deletes an account. Returns None.
        """
        return self.api_requests.request(method="DELETE", endpoint=f"accounts/{encode_id(account_id)}")
