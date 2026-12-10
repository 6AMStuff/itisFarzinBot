## v0.24.0 (2026-12-10)

### BREAKING CHANGE

- this project now targets bot accounts only. The is_bot flag and __bot_only__ plugin metadata are removed.

### Features

- **core**: add admins

### Bug Fixes

- **dispatcher**: dispatch handlers concurrently

### Code Refactoring

- prepare for pyrefly 1.5
- drop user-account support
- **dispatcher**: delegate to kurigram's dispatcher
- **settings**: stop defaulting plugins_repo to the official repo

### Build System

- **deps**: bump filelock (#66)
- **deps**: bump astral-sh/setup-uv (#63)
- **deps**: bump the uv-dependencies group across 1 directory with 7 updates (#67)
- **deps**: bump the uv-dependencies group with 4 updates (#62)
- drop obsolete `full` extra from install steps
- **deps**: mark kuricrypt as required
- **deps**: bump docker/login-action (#59)
- **deps**: Bump python (#61)
- **deps**: replace tgcrypto with kuricrypt

## v0.23.4 (2026-11-19)

### Bug Fixes

- **core**: handle unbalanced quotes in parse_arguments
- **plugins**: honor configured prefixes for status command
- **core**: re-export custom types after pyrogram types
- align dispatcher and plugin manager with the latest kurigram version

### Code Refactoring

- clone the plugins repository’s default branch
- **settings**: improve plugin name retrieval

### Maintenance

- drop python 3.10 support

### Build System

- **deps**: bump minimum kurigram version to 2.2.27

## v0.23.3 (2026-11-18)

### Bug Fixes

- **core**: discover builtin plugins independently of cwd

### Code Refactoring

- **settings**: update default client name

### Build System

- **deps**: bump all packages
- **deps**: Bump the uv-dependencies group with 5 updates (#60)
- **deps**: Bump the uv-dependencies group with 3 updates (#58)
- **deps**: Bump astral-sh/setup-uv (#57)
- **deps**: Bump virtualenv (#55)
- **deps**: Bump the github-actions-dependencies group with 3 updates (#53)
- **deps**: Bump the uv-dependencies group with 2 updates (#54)

### Continuous Integration

- **docker**: build multi-arch images with a per-platform matrix
- **docker**: build images per architecture with a matrix

## v0.23.2 (2026-10-22)

### Code Refactoring

- resolve all pyrefly diagnostics found in #52

### Build System

- **deps**: Bump the uv-dependencies group across 1 directory with 2 updates (#52)
- **deps**: Bump gitpython (#50)
- **deps**: Bump astral-sh/setup-uv (#49)

## v0.23.1 (2026-10-10)

### Bug Fixes

- **core**: check handler type before calling handler.check

## v0.23.0 (2026-10-10)

### BREAKING CHANGE

- the `bot` package is now `itisfarzinbot`; update all references.

### Features

- **settings**: use stdout logging when in_memory is enabled

### Bug Fixes

- resolve all pyrefly diagnostics with preset all
- **plugins**: define callback_data for inline buttons

### Code Refactoring

- package as itisfarzinbot
- **manager**: simplify plugins callback

### Build System

- **deps**: add typing-extensions to dev dependencies
- **deps**: Bump astral-sh/setup-uv (#47)
- **deps**: Bump the uv-dependencies group with 4 updates (#48)
- **deps**: Bump virtualenv (#46)
- **deps**: Bump the github-actions-dependencies group across 1 directory with 3 updates (#44)
- **deps**: Bump the uv-dependencies group across 1 directory with 8 updates (#45)

## v0.22.2 (2026-09-12)

### Bug Fixes

- **plugins**: add regex matches type check
- **bot**: pass proxy as is to pyrogram
- **core**: validate callbackquery message type before class change

### Code Refactoring

- **core**: use equality for plugin name filter
- **core**: simplify handler group calculation

### Maintenance

- **core**: improve warning messages

### Build System

- **deps**: Bump the uv-dependencies group across 1 directory with 5 updates
- **deps**: Bump the github-actions-dependencies group across 1 directory with 3 updates
- **deps**: Bump the uv-dependencies group across 1 directory with 5 updates
- **deps**: Bump the uv-dependencies group with 4 updates
- **deps**: Bump the github-actions-dependencies group across 1 directory with 3 updates
- **deps**: Bump the uv-dependencies group across 1 directory with 3 updates

## v0.22.1 (2026-07-14)

### Bug Fixes

- **core**: only reload plugins when force_load is enabled

### Code Refactoring

- **status**: add plugin count

### Build System

- **deps**: Bump the uv-dependencies group across 1 directory with 2 updates
- **deps**: Bump the github-actions-dependencies group across 1 directory with 7 updates

### Continuous Integration

- **dependabot**: rename dependency groups

## v0.22.0 (2026-06-27)

### Features

- **plugins**: add plugin detail view
- **core**: add collect_plugins for read-only plugin metadata

### Bug Fixes

- **core**: make get_handlers non-destructive unless reload requested
- **core**: reload the plugin before reimport

### Code Refactoring

- **plugins**: improve getdata
- **plugins**: fix typos
- **bot**: simplify _post_init call logic
- **core**: extract custom update type handling
- **bot**: resolve uv binary via shutil and pass args as list
- **bot**: prepare for pyrefly

### Maintenance

- **ruff**: enable cyclomatic complexity check
- **pyproject**: switch to pyrefly from mypy

### Documentation

- **readme**: improve setup and configuration docs

### Build System

- **deps**: Bump actions/checkout from 6.0.3 to 7.0.0
- **deps**: Bump the dependencies group across 1 directory with 3 updates
- **deps**: Bump the dependencies group across 1 directory with 3 updates
- **deps**: move pytest-asyncio into dev dependencies
- **docker**: optimize apk dependencies
- **docker**: optimize uv installation
- **docker**: reformat dockerfile

### Continuous Integration

- **dependabot**: change target-branch to main
- **python-tests**: scope workflow token to contents:read
- **dependabot**: set cooldown and group dependency for every ecosystem
- **python-tests**: only run on code changes
- **pre-commit**: enforce ruff, pyrefly, and conventional commits
- **github**: lock actions to exact commits
- **github**: change push trigger branch from main to dev

## v0.21.0 (2026-06-01)

### Features

- **types**: add pyrogram type re-exports
- **types**: add arguments parser to message
- **types**: add custom callback query type stub

### Bug Fixes

- **settings**: allow config.get to return none for missing keys
- **types**: use our message type in callback query
- **bot**: update dependency file paths
- **plugin-manager**: bypass disabled check for builtin plugins

### Code Refactoring

- **plugins**: improve response clarity and formatting
- **plugins**: simplify message.command check
- **bot**: reformat codebase
- **plugins**: switch to our types
- **dispatcher**: small tidy up
- **bot**: add type annotation for dependency_files

### Maintenance

- **ruff**: expand lint rules
- **deps**: add pytest-asyncio

### Build System

- **deps**: Bump the dependencies group across 1 directory with 6 updates
- **docker**: rename minimal flavor dockerfile
- **deps**: Bump docker/setup-buildx-action from 3 to 4
- **deps**: Bump docker/build-push-action from 6 to 7
- **deps**: Bump docker/metadata-action from 5 to 6
- **deps**: Bump docker/login-action from 3 to 4
- **deps**: Bump actions/checkout from 4 to 6

### Continuous Integration

- **github**: restrict push trigger to main to prevent duplicate runs
- **github**: fix python tests skip logic
- **github**: limit python tests to python 3.14 only
- **github**: add python tests
- **github**: configure dependabot

## v0.20.0 (2026-05-17)

### Features

- **bot**: add support for pyproject.toml dependencies

### Bug Fixes

- **plugin-manager**: don't load disabled plugins on startup
- **settings**: accept none as url parameter in url_parser

### Code Refactoring

- **bot**: update install requirements messages
- **bot**: replace os.path with pathlib in setup_plugins
- **bot**: improve requirements installation

### Maintenance

- **uv**: update packages
- **uv**: configure 7-day release delay

## v0.19.2 (2026-04-27)

### Maintenance

- **uv**: update packages

## v0.19.1 (2026-04-27)

### Bug Fixes

- **settings**: improve value handling in value class

### Code Refactoring

- **settings**: hardcode log name and directory

### Maintenance

- **uv**: update packages

## v0.19.0 (2026-02-28)

### Features

- **plugins**: add status plugin
- **core**: support client-less handler functions

### Code Refactoring

- **dispatcher**: update type annotations
- **bot**: rename builtin plugins to plugins

### Maintenance

- **commitizen**: drop major from bump map
- **git**: update ignore list

### Continuous Integration

- **github**: always add dev tags to docker images

## v0.18.1 (2026-02-26)

### Code Refactoring

- **core**: clean up dispatcher

### Maintenance

- **pyproject**: update version

### Build System

- **docker**: don't set the plugins repo environment

## v0.18.0 (2026-02-24)

### Features

- **settings**: turn config into a class

### Bug Fixes

- **settings**: don't skip null values in config

### Code Refactoring

- **bot**: make mypy happy
- **main**: move it under project
- **main**: use uvloop.run instead of asyncio.run

### Maintenance

- **itisfarzinbot**: support python 3.14

### Documentation

- **license**: update year
- **changelog**: regenrate it

### Build System

- **docker**: update ignore list
- **docker**: use python:3.14-alpine as base image

## v0.17.1 (2026-02-20)

### Features

- **types**: add custom message type stub
- **core**: import dispatcher

### Bug Fixes

- **dispatcher**: correct update process

### Code Refactoring

- **core**: remove commented-out code
- **core**: move notify_module to plugin manager
- **bot**: prepare for mypy strict
- **core**: prepare for mypy strict
- **types**: prepare for mypy strict
- **plugins**: prepare for mypy strict
- **settings**: prepare for mypy strict

### Maintenance

- **commitizen**: update configurations
- **mypy**: enable strict mode
- **pyproject**: add mypy
- **pyproject**: add ruff

### Styling

- **itisfarzinbot**: reformat to satisfy ruff

## v0.17.0 (2026-02-16)

### Features

- **itisfarzinbot**: switch to uv

### Maintenance

- **docker**: bind pip to uv pip
- **pyproject**: define project
- **commitizen**: remove the old config
- **pyproject**: set up commitizen

### Documentation

- **readme**: update prerequisites, add installation and running sections

### Build System

- **docker**: move uv pip wrapper into images

## v0.16.2 (2026-02-04)

### BREAKING CHANGE

- Every instance of settings should be changed to bot.settings

### Bug Fixes

- **plugin-manager**: skip dot-prefixed directories in plugins

### Code Refactoring

- **settings**: correct an invalid return value
- **bot**: make pyright happy
- **settings**: move it under project
- **plugins/data**: make pyright happy
- **plugins/manager**: make pyright happy
- **plugin-manager**: make pyright happy
- **settings**: make pyright happy

## v0.16.1 (2026-01-27)

### Code Refactoring

- **main**: drop default values when calling getenv
- **settings**: drop default values when calling getenv

### Build System

- **deps**: update kurigram to 2.2.17
- **docker**: chown to 1000:1000 in copies

## v0.16.0 (2025-12-28)

### BREAKING CHANGE

- Removed directories /config and /plugins; use /app/config and /app/plugins instead.

### Build System

- **docker**: correct mkdir command
- **docker**: update python environments
- **docker**: update labels
- **docker**: update volumes
- **docker**: include the config.sample.yaml file

### Continuous Integration

- **docker**: parallelize docker builds

## v0.15.3 (2025-12-27)

### Bug Fixes

- **main**: correct the requirements setup logic

## v0.15.2 (2025-12-07)

### Continuous Integration

- **github**: change the minimal tag to {branch}-minimal
- **github**: add workflow support for the minimal variant
- **docker**: add minimal variant

## v0.15.1 (2025-12-06)

### Build System

- **docker**: use python:3.13-alpine3.21 as the base image

## v0.15.0 (2025-12-06)

### Code Refactoring

- **plugin-manager**: rename set_plugin_status to set_plugins_status
- **plugin-manager**: minor code cleanups and improvements
- **plugin-manager**: enhance handling of empty plugins variables
- **plugin-manager**: remove the unreachable code from unload_plugins
- **settings**: use any for unspecified variable types
- **settings**: remove the unnecessary .to_str
- **settings**: replace optionals with nones
- **plugin-manager**: replace optionals with nones
- **plugin-manager**: drop the useless code in unload_plugins
- **plugin-manager**: remove the unreachable code from load_plugins
- **plugin-manager**: improve get_plugins
- **plugin-manager**: improve get_handlers
- **plugin-manager**: improve unload_plugins
- **plugin-manager**: improve load_plugins
- **plugin-manager**: improve modules_list
- **plugins/data**: little improvements for notify_module

### Build System

- **deps**: update `kurigram` to 2.2.15

## v0.14.4 (2025-11-10)

### Bug Fixes

- **settings**: update the default configurations

### Code Refactoring

- **settings**: improve the value class

### Styling

- **settings**: reformat code with black

## v0.14.3 (2025-11-03)

### Code Refactoring

- **deps**: add the default configurations

### Build System

- **docker**: cleaner user and ownership setup

## v0.14.2 (2025-10-26)

### Features

- **main**: add disable requirements setup config

## v0.14.1 (2025-10-09)

### Bug Fixes

- **settings**: use the environment's value in getdata
- **settings**: treat nones as empty strings

### Build System

- **deps**: update `GitPython` to 3.1.45
- **deps**: update `SQLAlchemy` to 2.0.43
- **deps**: update `kurigram` to 2.2.12

## v0.14.0 (2025-09-18)

### BREAKING CHANGE

- duh
- Rename the folder
- Migrate to yaml from .env

### Features

- **main**: clone the plugins repository based on the current branch
- **settings**: add value class
- **settings**: switch to yaml for the config file
- **main**: add in_memory support

### Code Refactoring

- **config**: drop it
- **core**: switch to settings from config
- **main**: adapt to the new getenv
- rename data folder to config
- **settings**: change admins delimiter to a space

### Styling

- **manager**: reformat code with black

### Build System

- **docker**: add version environment
- **deps**: update `kurigram` to 2.2.10
- **docker**: set in_memory to true
- **docker**: update labels

### Continuous Integration

- **github**: update docker tags
- **github**: add caching to docker workflow
- **github**: overhaul the docker workflow

## v0.13.3 (2025-07-28)

### BREAKING CHANGE

- TZ got replaced with tz in the config file

### Features

- **settings**: check for https proxy in proxy variable
- **settings**: add test mode variable
- **main**: auto set up plugins

### Bug Fixes

- **settings**: use os instead of settings for `_tz`'s getenv

### Code Refactoring

- **plugin-manager**: `config` to `settings`
- **settings**: deduplicate logging text and date format
- **settings**: use lowercase tz variable value for timezone
- **main**: `config` to `settings`
- **settings**: timezone clean up
- **main**: log requirements installations to log file

### Styling

- **settings**: manual and black reformat

### Continuous Integration

- **github**: fetch all commits
- **github**: update docker tag naming convention

## v0.13.2 (2025-07-23)

### Features

- **manager**: support cli

### Bug Fixes

- **plugin-manager**: handle non-pyrogram handlers

### Code Refactoring

- **drop-example-plugins**: the built-in plugins are good examples by themselves
- change `__all__` from list to tuple
- **.env.example**: update example values and improve clarity
- **settings**: use any and optional types
- **data**: mark as not bot only

### Styling

- **main**: reformat with black
- **pre-commit**: exclude .venv from linting

### Documentation

- **readme**: completely overhaul the content

### Build System

- **deps**: update `python-dotenv` to 1.1.1
- **deps**: update `sqlalchemy` to 2.0.41
- **deps**: update `kurigram` to 2.2.7
- **docker**: add the source label
- **docker**: add labels
- **docker**: exclude data and plugin directories
- **docker**: chown `/opt/venv` to user and group `abc`

### Continuous Integration

- **github**: add 6-letter commit SHA to dev branch builds
- **github**: set `BUILD_DATE` in build system
- **github**: improve repository name handling
- **github**: add docker build and push

## v0.13.1 (2025-07-08)

### Features

- **main**: add requirements installer

### Code Refactoring

- improve docker structure and remove setup.py

## v0.13.0 (2025-06-27)

### Bug Fixes

- **setup**: don't report environments on optional requirements

### Code Refactoring

- **core**: move plugin related methods to its own class

### Build System

- **docker**: add git package

## v0.12.3 (2025-06-17)

### Features

- **bot**: add `is_bot` and `__bot_only__` for plugins

### Bug Fixes

- **setup**: disable verbose for optional requirements

### Code Refactoring

- **main**: improve uvloop and initialization setup

### Build System

- **deps**: update `kurigram` to 2.2.6

## v0.12.2 (2025-06-14)

### Build System

- **docker**: install gcc and required dependencies
- **docker**: switch back to alpine
- **setup**: add support for optional packages

## v0.12.1 (2025-06-12)

### Features

- **bot**: use uvloop instead of built-in asyncio
- **bot**: add uptime variable

### Build System

- **deps**: update `kurigram` to 2.2.5

## v0.12.0 (2025-06-08)

### Features

- **deps**: [TMP] update `kurigram` to `4db3f39`

### Build System

- **docker**: switch to python 3.13-slim
- **deps**: update `kurigram` to 2.2.4

## v0.11.10 (2025-05-28)

### Features

- **settings**: add support for timezones

## v0.11.9 (2025-05-25)

### Features

- **settings**: improve logging

### Bug Fixes

- **settings**: correct proxy variable type for None

### Code Refactoring

- **settings**: config.py -> settings.py

### Build System

- **deps**: add socksio package

## v0.11.8 (2025-05-21)

### Features

- **bot**: Clamp plugin handler groups at 0
- **settings**: enable pool_pre_ping

### Build System

- **deps**: add PyMySQL package

## v0.11.7 (2025-05-17)

### Bug Fixes

- **manager**: add admin filter to plugins callback

## v0.11.6 (2025-05-16)

### Bug Fixes

- **settings**: correct a nested double quotes
- **manager**: support - (dash) in plugins callback regex

### Build System

- **docker**: rewrite the build system

## v0.11.5 (2025-05-15)

### Build System

- **docker**: improved structure

## v0.11.4 (2025-05-15)

### Bug Fixes

- **manager**: handle when there is no plugin in `plugins` command

### Code Refactoring

- **settings**: Allow passing plugin name to data methods

## v0.11.3 (2025-05-15)

### Build System

- **dependencies**: update `kurigram` to 2.2.3

## v0.11.2 (2025-05-15)

### Bug Fixes

- **config**: exclude venv folder from flake8 in pre commit

## v0.11.1 (2025-05-15)

### Features

- **config**: add pyproject.toml support for flake8

### Styling

- reformat code with black

## v0.11.0 (2025-05-15)

### Features

- **config**: configure pre commit
- **config**: configure black and flake8

### Styling

- **commitizen**: update changelog on bump
- **commitizen**: set up Commitizen

## v0.10.2 (2025-05-15)

### Code Refactoring

- **manager**: replace plugin's name '-' and '_' with spaces when displaying

## v0.10.1 (2025-05-15)

### Bug Fixes

- **plugins**: create databse tables before loading plugins
- **manager**: force plugin loading in plugins command

## v0.10.0 (2025-05-15)

### Features

- create SQL tables after loading plugins
- add test mode

### Bug Fixes

- **manager**: improve plugins command UI

### Code Refactoring

- **manager**: merge `load` and `unload` commands into a single function

## v0.9.1 (2025-05-15)

### Features

- ignore the data's content folder except for `.env.example`

## v0.9.0 (2025-05-15)

### Features

- **plugins**: implement `on_data_change` hook
- create database for missing plugin data
- move log file to data folder
- install dependencies of plugins
- **setup.py**: support for custom requirements file path
- **setup.py**: do not check for a new version of pip
- **setup.py**: Add verbose

### Code Refactoring

- **plugins**: update `notify_module_data_change` to use `modules_list`
- **plugins**: decompose `plugin_list` into focused functions
- **setup.py**: move environment setup to a function and update entry point
- rename `plugin_folder` to `plugins_folder`

## v0.8.0 (2025-05-15)

### Features

- **Docker**: include `data` folder and `requirements.txt` file in image
- **Docker**: include `data/.env.example` in image
- **Docker**: run `setup.py` to set up things
- **setup.py**: Suppress pip warnings
- **setup.py**: install requirements packages
- **Docker**: touch `/IS_CONTAINER` file
- add `setup.py`
- **Docker**: ignore `data` folder
- **Docker**: add .dockerignore
- **treewide**: update dependencies
- **Docker**: switch to python's container as the base

### Maintenance

- Flake8

## v0.7.0 (2025-05-15)

### Features

- only list plugins in plugins command
- only built-in plugins can have lower groups
- add `__all__` to all of plugins

### Maintenance

- change copyright owner's name to my real name

## v0.6.0 (2025-05-15)

### Features

- monospace the value of data
- update dependencies
- rename to `itisFarzinBot`
- ability to search inside of multiple folders for plugins

## v0.5.1 (2025-05-15)

### Features

- ignore `downloads` folder

## v0.5.0 (2025-05-15)

### Features

- add support for using symlink folders for plugins
- add regex version of cmd prefixes

## v0.4.2 (2025-05-15)

### Features

- add data plugin as a builtin plugin

### Bug Fixes

- wrong return type for getdata and deldata

## v0.4.1 (2025-05-15)

### Features

- add ability to get value from env on `getdata`
- use a metaclass for our client class

## v0.4.0 (2025-05-15)

### Features

- add an example plugin for new custom data feature
- add method to remove plugin's custom data
- add custom data row for plugins

### Maintenance

- `only_name` to `path_only` in `plugin_list` function

## v0.3.1 (2025-05-15)

### Features

- add support for disabling load of plugins

## v0.3.0 (2025-05-15)

### Features

- initial of database

## v0.2.0 (2025-05-15)

### Features

- rewrite plugin loader
- rewrite the config file

## v0.1.0 (2025-05-15)

### Features

- My own implementation of plugin loader
- add a wrapper for Client
- add Docker support
- make the log level configurable
- add the plugins folder to gitignore
- make the plugins folder configurable
- initialize BaseBot

### Bug Fixes

- symlink volumes correctly
