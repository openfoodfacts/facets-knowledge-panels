from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    HUNGER_GAME: str
    OPENFOODFACTS: str
    WIKIDATA: str
    TAXONOMY: str
    INAO: str
    OPENSTREETMAP: str

    model_config = SettingsConfigDict(env_prefix="FACETS_")


@lru_cache()
def settings():
    return Settings()


def openFoodFacts(country=None) -> str:
    url = settings().OPENFOODFACTS
    if country is None:
        return "https://" + url
    return "https://" + url.replace("world", country)
