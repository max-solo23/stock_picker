from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import os, requests

class PushNotificationInput(BaseModel):
    message: str = Field(..., description="Message text to send")

class PushNotificationTool(BaseTool):
    name: str = "Send a push notification"
    description: str = "Posts a Pushover message to the configured user/token"
    args_schema: type[BaseModel] = PushNotificationInput

    def _run(self, message: str) -> str:
        user = os.getenv("PUSHOVER_USER")
        token = os.getenv("PUSHOVER_TOKEN")
        if not user or not token:
            return "Missing PUSHOVER_USER or PUSHOVER_TOKEN"
        requests.post(
            "https://api.pushover.net/1/messages.json",
            data={"user": user, "token": token, "message": message},
            timeout=10,
        )
        print(f"Push: {message}")
        return '{"notification": "ok"}'

