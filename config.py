from dataclasses import dataclass
from os import getenv
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    bot_token: str = getenv("BOT_TOKEN", "")
    manager_target: str = getenv("MANAGER_TARGET", "demo_manager")


settings = Settings()
