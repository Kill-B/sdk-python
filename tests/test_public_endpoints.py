import unittest

from killb.exceptions import AuthenticationError, KillBApiError
from support import HttpMock, response


class RoutesTest(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        self.client = self.http.client

    def assert_sent(self, call, method, path, body=None):
        self.http.reply(response(200, {"ok": True}))
        call()
        self.assertEqual(self.http.last["method"], method)
        self.assertEqual(self.http.path, path)
        self.assertEqual(self.http.last["headers"]["Authorization"], "Bearer token-1")
        self.assertNotIn("Idempotency-Key", self.http.last["headers"])
        if body is not None:
            self.assertEqual(self.http.last["json"], body)

    def test_routes(self):
        c = self.client
        cases = [
            (lambda: c.Account.list(), "GET", "accounts", None),
            (lambda: c.Account.delete("acc-1"), "DELETE", "accounts/acc-1", None),
            (lambda: c.Banks.list("CO"), "GET", "banks?countryCode=CO", None),
            (lambda: c.ChannelingOperationTypes.list(), "GET", "channeling-operation-types", None),
            (lambda: c.Conversions.create({"quotationId": "q-1"}), "POST", "conversions", {"quotationId": "q-1"}),
            (lambda: c.Conversions.list(), "GET", "conversions", None),
            (lambda: c.Conversions.get_by_id("conv-1"), "GET", "conversions/conv-1", None),
            (lambda: c.Customer.create_pre_fund_account({"currency": "USDT", "network": "POLYGON"}), "POST",
             "customers/pre-fund/create", {"currency": "USDT", "network": "POLYGON"}),
            (lambda: c.Customer.get_liquidities(), "GET", "customers/liquidities", None),
            (lambda: c.Customer.get_balances(), "GET", "customers/balances", None),
            (lambda: c.Payins.create({"amount": 10}), "POST", "payins", {"amount": 10}),
            (lambda: c.Payins.list(), "GET", "payins", None),
            (lambda: c.Payins.get_by_id("payin-1"), "GET", "payins/payin-1", None),
            (lambda: c.Payouts.create({"amount": 10}), "POST", "payouts", {"amount": 10}),
            (lambda: c.Payouts.list(), "GET", "payouts", None),
            (lambda: c.Payouts.get_by_id("payout-1"), "GET", "payouts/payout-1", None),
            (lambda: c.Payouts.create_batch({"items": []}), "POST", "payouts/batch", {"items": []}),
            (lambda: c.Quotation.get_by_id("quo-1"), "GET", "quotations/quo-1", None),
            (lambda: c.Quotation.update("quo-1", {"fromAmount": 100, "toAmount": 400000}), "PATCH",
             "quotations/quo-1", {"fromAmount": 100, "toAmount": 400000}),
            (lambda: c.Ramps.get_by_id("ramp-1"), "GET", "ramps/ramp-1", None),
            (lambda: c.Ramps.update("ramp-1", {"accounts": [{"id": "acc-1", "amount": 1}]}), "PATCH", "ramps/ramp-1",
             {"accounts": [{"id": "acc-1", "amount": 1}]}),
            (lambda: c.User.get_by_id("user-1"), "GET", "users/user-1", None),
            (lambda: c.User.delete("user-1"), "DELETE", "users/user-1", None),
            (lambda: c.Webhook.create({"url": "https://example.com/hook"}), "POST", "webhooks",
             {"url": "https://example.com/hook"}),
            (lambda: c.Webhook.get(), "GET", "webhooks", None),
            (lambda: c.Webhook.update({"url": "https://example.com/hook"}), "PATCH", "webhooks",
             {"url": "https://example.com/hook"}),
            (lambda: c.Webhook.delete(), "DELETE", "webhooks", None),
            (lambda: c.Faker.cash_in("ramp-1"), "POST", "faker/cash-in", {"rampId": "ramp-1"}),
            (lambda: c.Faker.cash_out("ramp-1"), "POST", "faker/cash-out", {"rampId": "ramp-1"}),
        ]
        for call, method, path, body in cases:
            with self.subTest(path=path, method=method):
                self.assert_sent(call, method, path, body)

    def test_returns_the_parsed_body(self):
        self.http.reply(response(200, {"id": "payin-1"}))
        self.assertEqual(self.client.Payins.get_by_id("payin-1"), {"id": "payin-1"})

    def test_banks_list_returns_a_list(self):
        self.http.reply(response(200, [{"code": "001"}, {"code": "002"}]))
        self.assertEqual(self.client.Banks.list("CO"), [{"code": "001"}, {"code": "002"}])

    def test_url_encodes_path_parameters(self):
        self.client.Conversions.get_by_id("a/b c")
        self.assertEqual(self.http.path, "conversions/a%2Fb%20c")

    def test_sends_query_parameters_only_when_given(self):
        self.client.Payins.list({"page": 2, "limit": 10, "status": None})
        self.assertEqual(self.http.path, "payins?page=2&limit=10")

    def test_sends_no_query_string_for_an_empty_query(self):
        self.client.Account.list({})
        self.assertEqual(self.http.path, "accounts")

    def test_account_list_sends_the_new_filters(self):
        self.client.Account.list({"userId": "user-1", "type": "BREB", "email": "a@example.com"})
        self.assertEqual(self.http.path, "accounts?userId=user-1&type=BREB&email=a%40example.com")


class IdempotencyTest(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        c = self.http.client
        self.creates = {
            "payins": lambda key=None: c.Payins.create({}, idempotency_key=key),
            "payouts": lambda key=None: c.Payouts.create({}, idempotency_key=key),
            "payouts/batch": lambda key=None: c.Payouts.create_batch({}, idempotency_key=key),
            "conversions": lambda key=None: c.Conversions.create({}, idempotency_key=key),
        }

    def test_sends_the_key_when_given(self):
        for path, create in self.creates.items():
            with self.subTest(path=path):
                create("key-1")
                self.assertEqual(self.http.last["headers"]["Idempotency-Key"], "key-1")
                self.assertEqual(self.http.last["headers"]["Authorization"], "Bearer token-1")

    def test_sends_no_key_without_one(self):
        for path, create in self.creates.items():
            with self.subTest(path=path):
                create()
                self.assertNotIn("Idempotency-Key", self.http.last["headers"])


class EmptyBodyTest(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        self.client = self.http.client

    def test_routes_without_a_response_schema_return_none(self):
        c = self.client
        for name, call in [
            ("account delete", lambda: c.Account.delete("acc-1")),
            ("user delete", lambda: c.User.delete("user-1")),
            ("webhook delete", lambda: c.Webhook.delete()),
            ("faker cash in", lambda: c.Faker.cash_in("ramp-1")),
            ("faker cash out", lambda: c.Faker.cash_out("ramp-1")),
        ]:
            with self.subTest(name=name):
                self.http.reply(response(200, content=b""))
                self.assertIsNone(call())

    def test_whitespace_body_returns_none(self):
        self.http.reply(response(201, content=b"  \n"))
        self.assertIsNone(self.client.Faker.cash_in("ramp-1"))

    def test_batch_returns_the_body_as_received(self):
        self.http.reply(response(201, {"batchId": "b-1", "accepted": 2}))
        self.assertEqual(self.client.Payouts.create_batch({}), {"batchId": "b-1", "accepted": 2})


class FakerTest(unittest.TestCase):
    def test_production_client_raises_before_any_request(self):
        http = HttpMock(self, environment="PRODUCTION")
        logins = http.logins
        for name, call in [("cash_in", http.client.Faker.cash_in), ("cash_out", http.client.Faker.cash_out)]:
            with self.subTest(name=name):
                with self.assertRaises(KillBApiError) as raised:
                    call("ramp-1")
                self.assertIn("sandbox only", str(raised.exception))
        http.request.assert_not_called()
        self.assertEqual(http.logins, logins)


class ErrorPathTest(unittest.TestCase):
    def setUp(self):
        self.http = HttpMock(self)
        c = self.http.client
        self.calls = {
            "Account": lambda: c.Account.list(),
            "Banks": lambda: c.Banks.list("CO"),
            "ChannelingOperationTypes": lambda: c.ChannelingOperationTypes.list(),
            "Conversions": lambda: c.Conversions.get_by_id("conv-1"),
            "Customer": lambda: c.Customer.get_liquidities(),
            "Payins": lambda: c.Payins.list(),
            "Payouts": lambda: c.Payouts.create({}),
            "Quotation": lambda: c.Quotation.update("quo-1", {"fromAmount": 1, "toAmount": 1}),
            "Ramps": lambda: c.Ramps.update("ramp-1", {}),
            "User": lambda: c.User.get_by_id("user-1"),
            "Webhook": lambda: c.Webhook.get(),
            "Faker": lambda: c.Faker.cash_in("ramp-1"),
        }

    def test_401_raises_authentication_error(self):
        for name, call in self.calls.items():
            with self.subTest(resource=name):
                self.http.reply(response(401, {"message": "Unauthorized"}))
                with self.assertRaises(AuthenticationError) as raised:
                    call()
                self.assertEqual(str(raised.exception), "Authentication Failed")

    def test_other_errors_raise_killb_api_error_with_status_and_body(self):
        for name, call in self.calls.items():
            with self.subTest(resource=name):
                self.http.reply(response(400, {"errorCode": "GENERAL.0002"}))
                with self.assertRaises(KillBApiError) as raised:
                    call()
                self.assertNotIsInstance(raised.exception, AuthenticationError)
                self.assertIn("Error: 400", str(raised.exception))
                self.assertIn("GENERAL.0002", str(raised.exception))


class UsdAchPayoutTest(unittest.TestCase):
    def test_creates_a_usd_payout_to_an_ach_beneficiary(self):
        http = HttpMock(self)
        payout = {
            "preFundAccountId": "2b6f1c9e-a4d3-4e5f-b6a7-c8d9eafbfc1d",
            "amount": 250.5,
            "externalId": "payout-1001",
            "beneficiary": {
                "type": "ACH",
                "account": {
                    "firstName": "Jane",
                    "lastName": "Doe",
                    "email": "jane@example.com",
                    "phone": "+1-555-0100",
                    "document": {"type": "SSN", "number": "doc-1", "issuedCountryCode": "US"},
                    "bankName": "Example Bank",
                    "routingNumber": "routing-1",
                    "accountNumber": "account-1",
                    "accountType": "checking",
                    "countryCode": "US",
                },
            },
        }
        http.reply(response(201, {"id": "payout-1", "currency": "USD", "status": "CREATED"}))

        result = http.client.Payouts.create(payout, idempotency_key="payout-1001")

        self.assertEqual(http.last["method"], "POST")
        self.assertEqual(http.path, "payouts")
        self.assertEqual(http.last["json"], payout)
        self.assertEqual(http.last["headers"]["Idempotency-Key"], "payout-1001")
        self.assertEqual(result["currency"], "USD")


if __name__ == "__main__":
    unittest.main()
