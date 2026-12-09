from killb.api_requests import ApiRequests
from killb.account import Account
from killb.user import User
from killb.quotations import Quotation
from killb.savings import Savings
from killb.ramp import Ramps
from killb.payouts import Payouts
from killb.payins import Payins
from killb.conversions import Conversions
from killb.customer import Customer
from killb.banks import Banks
from killb.webhook import Webhook
from killb.channeling_operation_types import ChannelingOperationTypes
from killb.faker import Faker
from killb.types.common import LogoutResponse
from typing import Optional


class Client:
    """
        Client class to interact with the KillB API.

        This class serves as the main entry point to interact with various endpoints of the KillB API. It handles
        authentication and provides access to the Account, User, Quotation, and Savings API endpoints.

        Attributes
        ----------
        api_requests : ApiRequests
            An instance of the ApiRequests class used for making authenticated API requests.
        Account : Account
            An instance of the Account class to interact with account-related API endpoints.
        User : User
            An instance of the User class to interact with user-related API endpoints.
        Quotation : Quotation
            An instance of the Quotation class to interact with quotation-related API endpoints.
        Savings : Savings
            An instance of the Savings class to interact with savings-related API endpoints.
        Ramps, Payouts, Payins, Conversions, Customer, Banks, Webhook, ChannelingOperationTypes : ...
            The other resources of the API.
        Faker : Faker
            Simulates a ramp's cash-in and cash-out, in the sandbox only.

        Methods
        -------
        __init__(environment: str, email: str, password: str)
            Initializes the Client with the given credentials and authenticates the user.
    """
    def __init__(self, environment: str, email: str, password: str):
        self.api_requests = ApiRequests(environment=environment, email=email, password=password)
        self.api_requests.authenticate()
        self.Account = Account(self.api_requests)
        self.User = User(self.api_requests)
        self.Quotation = Quotation(self.api_requests)
        self.Savings = Savings(self.api_requests)
        self.Ramps = Ramps(self.api_requests)
        self.Payouts = Payouts(self.api_requests)
        self.Payins = Payins(self.api_requests)
        self.Conversions = Conversions(self.api_requests)
        self.Customer = Customer(self.api_requests)
        self.Banks = Banks(self.api_requests)
        self.Webhook = Webhook(api_requests=self.api_requests)
        self.ChannelingOperationTypes = ChannelingOperationTypes(self.api_requests)
        self.Faker = Faker(self.api_requests)

    def logout(self) -> Optional[LogoutResponse]:
        """
            Logs out and drops the cached access token. The next call logs in again with the stored credentials.

            The API revokes the user's session, so other clients or processes using the same credentials get 401
            until they log in again. The token is dropped whatever the API answers, including errors, timeouts
            and network errors, which are still raised. Without a valid token, no request is sent.

            Returns
            -------
            dict or None
                The logout response, or None when no request was sent.
        """
        return self.api_requests.logout()
