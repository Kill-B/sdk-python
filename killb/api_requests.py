import requests as re
from datetime import datetime, timedelta
from killb.exceptions import KillBApiError, AuthenticationError


class ApiRequests:
    """
        A class to handle API requests and authentication.

        Attributes:
        ----------
        base_url : str
            The base URL of the API.
        email : str
            The email for authentication.
        password : str
            The password for authentication.

        Methods:
        -------
        authenticate():
            Authenticates the user and retrieves an access token.
        token_expired() -> bool:
            Checks if the access token has expired.
        request(method, endpoint, **kwargs) -> dict:
            Makes a request to the API and handles authentication.
    """
    def __init__(self, environment: str, email: str, password: str):
        """
            Constructs all the necessary attributes for the APIRequests object.

            Parameters:
            ----------
            environment : str
                The environment that want to execute the API request.
            email : str
                The email for authentication.
            password : str
                The password for authentication.
        """
        self.environment = environment
        self.access_token = None
        self.base_url = ''
        self.email = email
        self.password = password
        self.expires_at = 0
        self.token_expiry = None
        self.headers = {"Authorization": f"Bearer {self.access_token}" if self.access_token else None}

    def get_base_url(self):
        """
            Get the base URL of the API.

            Returns:
            -------
            str
                Returns the base URL of the API.
        """
        if self.environment == 'SANDBOX':
            self.base_url = 'https://sandbox.killb.app/api/v2'
            return self.base_url
        if self.environment == 'PRODUCTION':
            self.base_url = 'https://killb.app/api/v2'
            return self.base_url
        raise KillBApiError('Environment not supported.')

    def token_expired(self):
        """
            Checks if the access token has expired.

            Returns:
            -------
            bool
                True if the token has expired, False otherwise.
        """
        if not self.token_expiry:
            return True
        return datetime.now() > self.token_expiry

    def request(self, method, endpoint, **kwargs):
        """
            Makes a request to the API and handles authentication.

            Parameters:
            ----------
            method : str
                The HTTP method (e.g., 'GET', 'POST', etc.).
            endpoint : str
                The API endpoint.
            **kwargs :
                Additional arguments to pass to the requests function.

            Returns:
            -------
            dict
                The response from the API as a dictionary.
        """
        if self.token_expired():
            self.refresh_token()

        url = f"{self.base_url}/{endpoint}"
        headers = {**self.headers, **(kwargs.pop("headers", None) or {})}
        response = re.request(method=method, url=url, headers=headers, **kwargs)
        return self.parse_response(response)

    @staticmethod
    def parse_response(response):
        """
            Raises on an error status and returns the parsed JSON body, or None when the body is empty.
        """
        if response.status_code == 401:
            raise AuthenticationError("Authentication Failed")
        elif not response.ok:
            raise KillBApiError(f"Error: {response.status_code} - {response.text}")

        content = response.content
        if isinstance(content, (bytes, str)) and not content.strip():
            return None
        return response.json()

    def logout(self):
        """
            Logs out and drops the cached access token.

            The token is dropped whatever the API answers, including errors, timeouts and network errors,
            which are still raised. With no cached token, or an expired one, no request is sent.

            Returns:
            -------
            dict or None
                The logout response, or None when no request was sent.
        """
        token = self.access_token
        is_valid = token is not None and not self.token_expired()
        self.access_token = None
        self.token_expiry = None
        self.headers["Authorization"] = None
        if not is_valid:
            return None
        response = re.request(method="POST", url=f"{self.base_url}/auth/logout",
                              headers={"Authorization": f"Bearer {token}"})
        return self.parse_response(response)

    def authenticate(self):
        """
            Authenticates the user and retrieves an access token.
        """
        response_auth = re.post(url=f'{self.get_base_url()}/auth/login',
                                data={"email": self.email, "password": self.password})
        response = response_auth.json()

        if response_auth.status_code >= 200:
            self.access_token = response["accessToken"]
            self.headers["Authorization"] = f"Bearer {self.access_token}"
            expires_in = response["expiresIn"]
            self.token_expiry = datetime.now() + timedelta(seconds=expires_in)
        else:
            raise AuthenticationError(f"Authentication Failed: {response.text}")

    def refresh_token(self):
        if self.email and self.password:
            self.authenticate()
        else:
            raise AuthenticationError("Cannot refresh token without credentials")
