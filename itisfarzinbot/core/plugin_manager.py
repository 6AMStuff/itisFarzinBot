import importlib
import inspect
import logging
import os
import pkgutil
import sys
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import override

from pyrogram.client import Client
from pyrogram.handlers.handler import Handler
from sqlalchemy import select
from sqlalchemy.orm import Session

from itisfarzinbot.settings import DataBase, PluginDatabase, Settings


@dataclass
class PluginInfo:
    path: Path
    enabled: bool
    size: int
    handlers: list[tuple[Handler[Callable[..., object]], int]]


class PluginManager(Client):
    plugins: dict[str, str | list[str]] | None = None
    plugins_path: str = ""
    builtin_plugins: str = ""

    def post_init(self) -> None:
        if self.plugins is None:
            return

        self.plugins_path = str(self.plugins["root"])
        _ = self.custom_load_plugins(folder=self.builtin_plugins)

    def modules_list(
        self, folder: str | list[str] | set[str] | None = None
    ) -> Iterator[tuple[str, Path]]:
        targets: list[str] = (
            list(folder)
            if isinstance(folder, (list, set))
            else [folder if folder is not None else self.plugins_path]
        )

        for path_str in targets:
            if path_str == self.builtin_plugins:
                yield from self.internal_modules_list()
                continue

            for root, dirs, files in os.walk(
                path_str.replace(".", os.sep), followlinks=True
            ):
                # Skip dot-prefixed directories
                dirs[:] = [d for d in dirs if not d.startswith(".")]
                for file in files:
                    if file.endswith(".py"):
                        path = Path(root) / file
                        yield ".".join(path.with_suffix("").parts), path

    def internal_modules_list(self) -> Iterator[tuple[str, Path]]:
        package = importlib.import_module(
            self.builtin_plugins.replace("/", ".")
        )
        for info in pkgutil.iter_modules(package.__path__):
            name = f"{package.__name__}.{info.name}"
            file = importlib.import_module(name).__file__
            if file is not None:
                yield name, Path(file)

    def get_plugins(
        self, folder: str | list[str] | set[str] | None = None
    ) -> Iterator[str]:
        targets: list[str] = (
            list(folder)
            if isinstance(folder, (list, set))
            else [folder if folder is not None else self.plugins_path]
        )

        for module_name, path in self.modules_list(targets):
            module = importlib.import_module(module_name)
            if getattr(module, "__plugin__", False):
                yield path.stem

    def collect_plugins(
        self, folder: str | list[str] | set[str] | None = None
    ) -> dict[str, PluginInfo]:
        plugins: dict[str, PluginInfo] = {}

        for module_name, path in self.modules_list(folder=folder):
            module = importlib.import_module(module_name)
            if not getattr(module, "__plugin__", False):
                continue

            plugins[path.stem] = PluginInfo(
                path=path,
                enabled=self.get_plugin_status(path.stem),
                size=path.stat().st_size,
                handlers=list(self.get_handlers([path.stem], folder=folder)),
            )

        return plugins

    def module_handlers(
        self, module: object, group_offset: int
    ) -> Iterator[tuple[Handler[Callable[..., object]], int]]:
        members: list[tuple[str, object]] = inspect.getmembers(module)
        for _, obj in members:
            handlers: (
                list[tuple[Handler[Callable[..., object]], int]] | None
            ) = getattr(obj, "handlers", None)
            if not isinstance(handlers, list):
                continue

            for handler, group in handlers:
                group = max(group + group_offset, 0)
                yield (handler, group)

    def get_handlers(
        self,
        plugins: str | list[str] | set[str] | None = None,
        folder: str | list[str] | set[str] | None = None,
        reload: bool = False,
    ) -> Iterator[tuple[Handler[Callable[..., object]], int]]:
        group_offset = 0 if folder == self.builtin_plugins else 1
        plugins_set: set[str] = set(
            plugins.split(",")
            if isinstance(plugins, str)
            else (plugins if plugins is not None else [])
        )

        for module_name, path in self.modules_list(folder=folder):
            if path.stem not in plugins_set:
                continue

            if reload:
                old_module = sys.modules.get(module_name)
                if old_module is not None:
                    for handler, group in self.module_handlers(
                        old_module, group_offset
                    ):
                        if self.handler_is_loaded(handler, group):
                            self.remove_handler(handler, group)

                    del sys.modules[module_name]

            module = importlib.import_module(module_name)
            yield from self.module_handlers(module, group_offset)

    def handler_is_loaded(
        self, handler: Handler[Callable[..., object]], group: int = 0
    ) -> bool:
        result = self.dispatcher.groups.get(group)
        return result is not None and handler in result

    def set_plugins_status(
        self, plugins: list[str] | set[str] | str | None, enabled: bool = True
    ) -> None:
        if plugins is None:
            return

        plugins_set: set[str] = set(
            plugins.split(",") if isinstance(plugins, str) else plugins
        )

        with Session(Settings.engine) as session:
            for plugin in plugins_set:
                _ = session.merge(PluginDatabase(name=plugin, enabled=enabled))

            session.commit()

    def get_plugin_status(self, plugin: str) -> bool:
        with Session(Settings.engine) as session:
            enabled = session.execute(
                select(PluginDatabase.enabled).where(
                    PluginDatabase.name == plugin
                )
            ).scalar()
            return bool(enabled)

    @override
    def load_plugins(self) -> None:
        _ = self.custom_load_plugins()

    def custom_load_plugins(
        self,
        plugins: str | list[str] | None = None,
        folder: str | list[str] | None = None,
        force_load: bool = False,
    ) -> dict[str, str]:
        result = {}
        plugins_set: set[str] = set(
            plugins.split(",")
            if isinstance(plugins, str)
            else (plugins if plugins is not None else [])
        )
        all_plugins = set(self.get_plugins(folder=folder))
        plugins_set = plugins_set if len(plugins_set) > 0 else all_plugins
        valid_plugins = plugins_set.intersection(all_plugins)
        disabled_plugins = set()

        if not force_load:
            with Session(Settings.engine) as session:
                stmt = select(PluginDatabase.name).where(
                    PluginDatabase.name.in_(plugins_set),
                    PluginDatabase.enabled.is_(False),
                )
                disabled_plugins = set(session.execute(stmt).scalars().all())

        if isinstance(folder, str) and folder == self.builtin_plugins:
            disabled_plugins = set()

        plugins_set.difference_update(
            disabled_plugins.intersection(valid_plugins)
        )
        self.set_plugins_status(plugins_set, True)

        for handler in self.get_handlers(
            plugins_set, folder=folder, reload=force_load
        ):
            callback_name = handler[0].callback.__name__
            if not self.handler_is_loaded(*handler):
                _ = self.add_handler(*handler)
                result[callback_name] = "Handler loaded"
                logging.info(f"{callback_name} handler has been loaded")
            else:
                result[callback_name] = "Failed to load handler"
                logging.warning(
                    f"Failed to load {callback_name} handler "
                    "because it is already loaded"
                )

        DataBase.metadata.create_all(Settings.engine)
        return result

    def unload_plugins(
        self,
        plugins: str | list[str] | None = None,
        folder: str | list[str] | None = None,
    ) -> dict[str, str]:
        result = {}
        plugins_set: set[str] = set(
            plugins.split(",")
            if isinstance(plugins, str)
            else (plugins if plugins is not None else [])
        ).intersection(self.get_plugins(folder=folder))

        self.set_plugins_status(plugins_set, False)

        for handler in self.get_handlers(plugins_set, folder=folder):
            callback_name = handler[0].callback.__name__
            if self.handler_is_loaded(*handler):
                self.remove_handler(*handler)
                result[callback_name] = "Handler unloaded"
                logging.info(f"{callback_name} handler has been unloaded")
            else:
                result[callback_name] = "Failed to unload handler"
                logging.warning(
                    f"Failed to unload {callback_name} handler, "
                    "it is not loaded."
                )

        return result

    async def call_data_change(self, name: str) -> bool:
        name = Path(name).stem

        for module_name, path in self.modules_list():
            if path.stem != name:
                continue

            module = importlib.import_module(module_name)
            on_data_change: Callable[[], object] | None = getattr(
                module, "on_data_change", None
            )
            if on_data_change is not None:
                try:
                    if inspect.iscoroutinefunction(on_data_change):
                        await on_data_change()
                    else:
                        _ = on_data_change()
                except Exception as e:
                    logging.error(
                        "Error executing 'on_data_change' in"
                        f" {module_name}: {e}"
                    )
                    return False

                return True

        return False
