# Kill-B Python SDK

## This is the official Python SDK for interacting with the Kill-B API V2.

--------

## Installation

You can install the SDK via pip:

```bash
  pip install killb-sdk
```

### Requirements

This SDK requires only the requests library. You can install it using pip:

```bash
  pip install requests
```

## Usage

### Authentication

To start using the SDK, you need to authenticate with your Kill-B API credentials:

```python
from killb.client import Client

# ENVIRONMENT -> available environment is SANDBOX and PRODUCTION - please test first to go to PRODUCTION

# Replace with your environment, email and password
client = Client(environment="SANDBOX", email="your@email.com", password="your_password")
```

`SANDBOX` calls `https://sandbox.killb.app/api/v2` and `PRODUCTION` calls `https://killb.app/api/v2`.

> **Upgrading to 2.0.0:** `Client` and `ApiRequests` no longer take an `api_key` argument, and the SDK no longer sends that key with its requests; the KillB API never used it. If your code passes `api_key=...`, remove that argument.

### Creating a User

You can create a user using the User class:

```python
    user_data = {
            "type": "PERSON",
            "data": {
                "firstName": "Bruce",
                "lastName": "Wayne",
                "dateOfBirth": "1982-01-28",
                "email": "wayne@batman.com",
                "phone": "+5511933222111",
                "document": {
                    "type": "PASSPORT",
                    "number": "BAT0001",
                    "issuedCountryCode": "US"
                },
                "address": {
                    "street1": "Street1",
                    "zipCode": "00315",
                    "city": "Gotham",
                    "countryCode": "US",
                    "state": "GO"
                }
            }
    }

    user_client = client.User.create(user_data)
    print("User created successfully:", user_client)
```


### Creating Account

You can create account using the Account class:

````python
    account_data = {
	"type": "SPEI",
	"userId": user["id"],
	"data": {
		"firstName": "Selina",
		"lastName": "Kyle",
		"nationality": "MX",
		"kycProfile": {"isPep": False, "sourceOfFunds": "EMPLOYMENT"},
        "phone": "+5511933222111",
        "email": "selina@cat.com",
        "bankCode": "1211",
        "countryCode": "MX",
        "clabe": "ASDFASDFASDFA",
		"document": {
            "type": "PASSPORT",
			"number": "CAT221122",
			"issuedCountryCode": "US"
		    }
	    }
    }

    account = client.Account.create(account_data)
    print("Account created successfully:", account)
````

### Resources

`Client` exposes one attribute per resource: `Account`, `User`, `Quotation`, `Ramps`, `Savings`, `Payouts`, `Payins`, `Conversions`, `Customer`, `Banks`, `Webhook`, `ChannelingOperationTypes` and `Faker`. All values in the examples below are fictitious.

### Accounts

```python
from killb.types.account import AccountType

page = client.Account.list({"userId": user["id"], "type": AccountType.BREB.value})
client.Account.delete(account["id"])
```

### Banks

```python
banks = client.Banks.list("CO")
```

### Payouts

Create calls for payouts, payout batches, payins and conversions take an optional `idempotency_key`, sent as the `Idempotency-Key` header. Retrying with the same key doesn't create a second operation.

```python
payout = client.Payouts.create({
    "preFundAccountId": pre_fund["id"],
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
}, idempotency_key="payout-1001")

payouts = client.Payouts.list({"status": "COMPLETED", "page": 1})
same = client.Payouts.get_by_id(payout["id"])
batch = client.Payouts.create_batch({"preFundAccountId": pre_fund["id"], "items": [...]}, idempotency_key="batch-1001")
```

The beneficiary types are in `killb.types.payouts`: `BankBeneficiary`, `BrebBeneficiary`, `WalletBeneficiary`, `AchBeneficiary`, `WireBeneficiary` and `SwiftBeneficiary`.

### Payins and conversions

```python
payin = client.Payins.create({...}, idempotency_key="payin-1001")
payins = client.Payins.list({"page": 1, "limit": 20})

types = client.ChannelingOperationTypes.list()
conversion = client.Conversions.create({...}, idempotency_key="conversion-1001")
conversions = client.Conversions.list({"statusGroup": "completed"})
client.Conversions.upload_document(conversion["id"], "INVOICE", "./invoice.pdf")
```

### Quotations and ramps

```python
quotation = client.Quotation.get_by_id(quotation_id)
quotation = client.Quotation.update(quotation_id, {"fromAmount": 100, "toAmount": 400000})

ramp = client.Ramps.get_by_id(ramp_id)
ramp = client.Ramps.update(ramp_id, {"accounts": [{"id": account["id"], "amount": 100}]})
client.Ramps.upload_document(ramp_id, "INVOICE", b"...", filename="invoice.pdf")
```

### Documents

Uploads take a path (`str` or `Path`), `bytes` or a file opened in binary mode, and an optional filename. Without one, a path or an open file keeps its file's name and bytes are sent as `document`. A missing path raises `FileNotFoundError` and any other input raises `TypeError`, before any request.

```python
client.User.upload_person_document(user["id"], "PASSPORT", "./passport-front.jpg",
                                   back_document=b"...", back_filename="passport-back.jpg")
client.User.upload_company_document(company["id"], "RFC", "./rfc.pdf")
```

### Users, customer and webhooks

```python
user = client.User.get_by_id(user_id)
client.User.delete(user_id)

balances = client.Customer.get_balances()
liquidities = client.Customer.get_liquidities()
pre_fund = client.Customer.create_pre_fund_account({"currency": "USDT", "network": "POLYGON"})

client.Webhook.create({"url": "https://example.com/webhooks/killb", "secret": "...", "events": [...]})
webhook = client.Webhook.get()
client.Webhook.update({"url": "https://example.com/webhooks/killb-v2"})
client.Webhook.delete()
```

### Sandbox simulations

`client.Faker` works only in `SANDBOX`. In `PRODUCTION` it raises `KillBApiError` and sends no request.

```python
client.Faker.cash_in(ramp["id"])
client.Faker.cash_out(ramp["id"])
```

### Logout

```python
client.logout()
```

- The next call logs in again with the client's credentials.
- The API revokes the user's session on logout: other clients or processes using the same credentials get 401 until they log in again.
- The token is dropped even when the API answers with an error or doesn't answer; the error is still raised. Without a valid token, `logout()` sends no request and returns `None`.

### Errors

A 401 raises `AuthenticationError("Authentication Failed")`. Any other error raises `KillBApiError` with the HTTP status and the response body in its message. Routes that answer with an empty body return `None`.

------

For more detailed documentation and examples, please refer to the [API documentation](https://killbapi.stoplight.io/docs/killb-v2/365bbddbae725-api-version-2-0-new-features-overview).
