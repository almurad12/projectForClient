from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class SimpleTokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth = request.headers.get("Authorization")

        if not auth:
            return None   # allow anonymous (for login, audit etc)

        if not auth.startswith("Token "):
            raise AuthenticationFailed("Invalid token header")

        try:
            token = auth.replace("Token ", "")
            user_id, role, factory_id = token.split("|")
        except ValueError:
            raise AuthenticationFailed("Invalid token format")

        user = {
            "userId": user_id,
            "role": role,
            "factoryId": factory_id
        }

        return (user, None)
