from pathlib import Path

from fastapi_startkit import Application
from fastapi_startkit.logging import LogProvider
from fastapi_startkit.skills import AISkillProvider

from config.app import AppConfig
from config.fastapi import FastAPIConfig
from config.logging import LoggingConfig
from providers.fastapi_provider import FastapiProvider

app: Application = Application(
    base_path=Path(__file__).resolve().parent.parent,
    config=AppConfig,
    providers=[
        AISkillProvider,
        (LogProvider, LoggingConfig),
        (FastapiProvider, FastAPIConfig),
    ],
)
