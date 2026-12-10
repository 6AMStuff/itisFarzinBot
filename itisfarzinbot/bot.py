import time
from typing import override

from pyrogram.client import Client

from itisfarzinbot.settings import DataBase, Settings

from .core import Core, Dispatcher


class BotMeta(type):
    def __call__(cls, *args: object, **kwargs: object) -> "Bot":
        instance: Bot = super().__call__(*args, **kwargs)
        instance.post_init()
        return instance


class Bot(Core, Client, metaclass=BotMeta):
    uptime: float = 0

    @override
    def post_init(self) -> None:
        self.builtin_plugins = "itisfarzinbot/plugins"
        self.uptime = time.time()
        self.dispatcher = Dispatcher(self)
        DataBase.metadata.create_all(Settings.engine)

        super().post_init()
