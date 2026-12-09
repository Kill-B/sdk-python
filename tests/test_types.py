import json
import typing
import unittest
from pathlib import Path

from killb.types import account, payouts

OPENAPI = json.loads((Path(__file__).parent / "fixtures" / "openapi_accounts.json").read_text())

EXISTING_ACCOUNT_DATA = {"PSE", "SPEI", "WALLET"}


def type_name(account_type):
    return "".join(part.capitalize() for part in account_type.split("_")) + "AccountData"


class AccountTypeTest(unittest.TestCase):
    def test_members_equal_the_openapi_enum(self):
        self.assertEqual([member.value for member in account.AccountType], OPENAPI["accountTypes"])
        self.assertEqual([member.name for member in account.AccountType], OPENAPI["accountTypes"])

    def test_one_data_type_per_account_type_with_the_openapi_fields(self):
        for account_type, fields in OPENAPI["accountData"].items():
            if account_type in EXISTING_ACCOUNT_DATA:
                continue
            with self.subTest(account_type=account_type):
                data_type = getattr(account, type_name(account_type))
                self.assertEqual(sorted(data_type.__annotations__), fields)

    def test_breb_has_a_data_type(self):
        self.assertTrue(hasattr(account, "BrebAccountData"))

    def test_account_data_type_stays_str(self):
        self.assertIs(account.AccountData.__annotations__["type"], str)

    def test_data_unions_keep_the_existing_types_and_add_the_new_ones(self):
        new_types = {getattr(account, type_name(t)) for t in OPENAPI["accountData"] if t not in EXISTING_ACCOUNT_DATA}
        existing = {account.WalletAccount, account.PSEAccount, account.SPEIAccount}
        for holder in (account.AccountData, account.AccountCreateResponse, account.AccountByQueryResponse):
            with self.subTest(holder=holder.__name__):
                members = set(typing.get_args(holder.__annotations__["data"]))
                self.assertTrue(existing <= members)
                self.assertTrue(new_types <= members)


class BeneficiaryTest(unittest.TestCase):
    NAMES = {"BANK": "BankBeneficiary", "BREB": "BrebBeneficiary", "WALLET": "WalletBeneficiary",
             "ACH": "AchBeneficiary", "WIRE": "WireBeneficiary", "SWIFT": "SwiftBeneficiary"}

    def test_one_beneficiary_per_openapi_type(self):
        self.assertEqual(sorted(self.NAMES), sorted(OPENAPI["beneficiaryTypes"]))
        for beneficiary_type, name in self.NAMES.items():
            with self.subTest(beneficiary_type=beneficiary_type):
                beneficiary = getattr(payouts, name)
                self.assertEqual(typing.get_args(beneficiary.__annotations__["type"]), (beneficiary_type,))

    def test_each_beneficiary_account_has_the_openapi_fields(self):
        for beneficiary_type, name in self.NAMES.items():
            with self.subTest(beneficiary_type=beneficiary_type):
                account_type = getattr(payouts, name).__annotations__["account"]
                self.assertEqual(sorted(account_type.__annotations__), OPENAPI["beneficiaryAccounts"][beneficiary_type])

    def test_payout_inputs_accept_the_beneficiaries(self):
        expected = {getattr(payouts, name) for name in self.NAMES.values()}
        self.assertEqual(set(typing.get_args(payouts.CreatePayoutInput.__annotations__["beneficiary"])), expected)
        self.assertEqual(set(typing.get_args(payouts.BatchPayoutItem.__annotations__["beneficiary"])), expected)


if __name__ == "__main__":
    unittest.main()
