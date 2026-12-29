from quisentrax.core.config import Settings


def test_get_settings():
    settings = Settings(_env_file=None)  # type: ignore
    assert settings.app_name == "Quisentrax"
    assert settings.environment == "development"
