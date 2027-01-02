"""seperate file for tests of dataquality_kp"""

import aiohttp
import pytest

from app import off
from app.i18n import active_translation
from app.knowledge_panels import KnowledgePanels

from .test_utils import mock_async_get_factory, tidy_html


@pytest.fixture(autouse=True)
def auto_activate_lang():
    """auto activate translations for each function"""
    with active_translation():
        yield


async def test_data_quality_kp_with_world(monkeypatch):
    """test_data_quality_kp_with_world"""
    expected_url = "https://world.openfoodfacts.org/facets/data-quality-errors.json"
    base_url = "https://world.openfoodfacts.org/facets/data-quality-errors"
    json_content = {
        "count": 129,
        "tags": [
            {
                "id": "en:ecoscore-production-system-no-label",
                "known": 0,
                "name": "ecoscore-production-system-no-label",
                "products": 1848,
                "url": f"{base_url}/ecoscore-production-system-no-label",
            },
            {
                "id": "en:no-packaging-data",
                "known": 0,
                "name": "no-packaging-data",
                "products": 1788,
                "url": f"{base_url}/no-packaging-data",
            },
            {
                "id": "en:ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "known": 0,
                "name": "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "products": 1778,
                "url": (
                    f"{base_url}/" "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown"
                ),
            },
        ],
    }

    monkeypatch.setattr(
        aiohttp.ClientSession,
        "get",
        mock_async_get_factory(expected_url, json_content=json_content),
    )
    result = await KnowledgePanels(facet="world").data_quality_kp()
    first_element = result["Quality"]["elements"][0]
    first_element["text_element"]["html"] = tidy_html(first_element["text_element"]["html"])
    expected_text = """
    <ul>
        <p>The total number of issues are <b>129</b></p>
        <li>
            <a href="https://world.openfoodfacts.org/facets/data-quality-errors/ecoscore-production-system-no-label">1848 products with ecoscore-production-system-no-label</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/data-quality-errors/no-packaging-data">1788 products with no-packaging-data</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/data-quality-errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown">1778 products with ecoscore-origins-of-ingredients-origins-are-100-percent-unknown</a>
        </li>
    </ul>
    """  # noqa: E501  # allow long lines
    # assert html separately to have better output in case of error
    assert first_element["text_element"]["html"] == tidy_html(expected_text)
    # now replace it for concision of output
    first_element["text_element"]["html"] = "ok"
    assert result == {
        "Quality": {
            "elements": [
                {
                    "element_type": "text",
                    "text_element": {
                        "html": "ok",
                        "source_text": "Data-quality issues",
                        "source_url": "https://world.openfoodfacts.org/facets/data-quality-errors",
                    },
                }
            ],
            "title_element": {"title": "Data-quality issues related to "},
        }
    }


async def test_data_quality_kp_with_country(monkeypatch):
    """test_data_quality_kp_with_country"""
    expected_url = "https://tr-en.openfoodfacts.org/facets/data-quality-errors.json"
    base_url = "https://tr-en.openfoodfacts.org/facets/data-quality-errors"
    json_content = {
        "count": 129,
        "tags": [
            {
                "id": "en:ecoscore-production-system-no-label",
                "known": 0,
                "name": "ecoscore-production-system-no-label",
                "products": 1848,
                "url": f"{base_url}/ecoscore-production-system-no-label",
            },
            {
                "id": "en:no-packaging-data",
                "known": 0,
                "name": "no-packaging-data",
                "products": 1788,
                "url": f"{base_url}/no-packaging-data",
            },
            {
                "id": "en:ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "known": 0,
                "name": "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "products": 1778,
                "url": (
                    f"{base_url}/" "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown"
                ),
            },
        ],
    }

    monkeypatch.setattr(
        aiohttp.ClientSession,
        "get",
        mock_async_get_factory(expected_url, json_content=json_content),
    )
    result = await KnowledgePanels(
        facet="country", value="Turkey", country="Hungary"
    ).data_quality_kp()
    first_element = result["Quality"]["elements"][0]
    first_element["text_element"]["html"] = tidy_html(first_element["text_element"]["html"])
    expected_text = """
    <ul>
        <p>The total number of issues are <b>129</b></p>
        <li>
            <a href="https://tr-en.openfoodfacts.org/facets/data-quality-errors/ecoscore-production-system-no-label">1848 products with ecoscore-production-system-no-label</a>
        </li>
        <li>
            <a href="https://tr-en.openfoodfacts.org/facets/data-quality-errors/no-packaging-data">1788 products with no-packaging-data</a>
        </li>
        <li>
            <a href="https://tr-en.openfoodfacts.org/facets/data-quality-errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown">1778 products with ecoscore-origins-of-ingredients-origins-are-100-percent-unknown</a>
        </li>
    </ul>
    """  # noqa: E501  # allow long lines
    # assert html separately to have better output in case of error
    assert first_element["text_element"]["html"] == tidy_html(expected_text)
    # now replace it for concision of output
    first_element["text_element"]["html"] = "ok"
    assert result == {
        "Quality": {
            "elements": [
                {
                    "element_type": "text",
                    "text_element": {
                        "html": "ok",
                        "source_text": "Data-quality issues",
                        "source_url": "https://tr-en.openfoodfacts.org/facets/data-quality-errors",
                    },
                }
            ],
            "title_element": {"title": "Data-quality issues related to Turkey "},
        }
    }


async def test_data_quality_kp_with_one_facet_and_value(monkeypatch):
    """test_data_quality_kp_with_one_facet_and_value"""
    expected_url = "https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors.json"
    base_url = "https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors"
    json_content = {
        "count": 181,
        "tags": [
            {
                "id": "en:ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "known": 0,
                "name": "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "products": 7898,
                "url": (
                    f"{base_url}/" "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown"
                ),
            },
            {
                "id": "en:ecoscore-production-system-no-label",
                "known": 0,
                "name": "ecoscore-production-system-no-label",
                "products": 7883,
                "url": f"{base_url}/ecoscore-production-system-no-label",
            },
            {
                "id": "en:no-packaging-data",
                "known": 0,
                "name": "no-packaging-data",
                "products": 6406,
                "url": f"{base_url}/no-packaging-data",
            },
        ],
    }

    monkeypatch.setattr(
        aiohttp.ClientSession,
        "get",
        mock_async_get_factory(expected_url, json_content=json_content),
    )
    result = await KnowledgePanels(facet="brand", value="lidl").data_quality_kp()
    first_element = result["Quality"]["elements"][0]
    first_element["text_element"]["html"] = tidy_html(first_element["text_element"]["html"])
    expected_text = """
    <ul>
        <p>The total number of issues are <b>181</b></p>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown">7898 products with ecoscore-origins-of-ingredients-origins-are-100-percent-unknown</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/ecoscore-production-system-no-label">7883 products with ecoscore-production-system-no-label</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/no-packaging-data">6406 products with no-packaging-data</a>
        </li>
    </ul>
    """  # noqa: E501  # allow long lines
    # assert html separately to have better output in case of error
    assert first_element["text_element"]["html"] == tidy_html(expected_text)
    # now replace it for concision of output
    first_element["text_element"]["html"] = "ok"
    assert result == {
        "Quality": {
            "elements": [
                {
                    "element_type": "text",
                    "text_element": {
                        "html": "ok",
                        "source_text": "Data-quality issues",
                        "source_url": "https://world.openfoodfacts.org/facets/brands/lidl/"
                        + "data-quality-errors",
                    },
                }
            ],
            "title_element": {"title": "Data-quality issues related to brand lidl"},
        }
    }


async def test_data_quality_kp_with_one_facet_and_value_plural_facet(monkeypatch):
    """test_data_quality_kp_with_one_facet_and_value_plural_facet"""
    expected_url = "https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors.json"
    base_url = "https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors"
    json_content = {
        "count": 181,
        "tags": [
            {
                "id": "en:ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "known": 0,
                "name": "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "products": 7898,
                "url": (
                    f"{base_url}/" "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown"
                ),
            },
            {
                "id": "en:ecoscore-production-system-no-label",
                "known": 0,
                "name": "ecoscore-production-system-no-label",
                "products": 7883,
                "url": f"{base_url}/ecoscore-production-system-no-label",
            },
            {
                "id": "en:no-packaging-data",
                "known": 0,
                "name": "no-packaging-data",
                "products": 6406,
                "url": f"{base_url}/no-packaging-data",
            },
        ],
    }

    monkeypatch.setattr(
        aiohttp.ClientSession,
        "get",
        mock_async_get_factory(expected_url, json_content=json_content),
    )
    result = await KnowledgePanels(facet="brands", value="lidl").data_quality_kp()
    first_element = result["Quality"]["elements"][0]
    first_element["text_element"]["html"] = tidy_html(first_element["text_element"]["html"])
    expected_text = """
    <ul>
        <p>The total number of issues are <b>181</b></p>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown">7898 products with ecoscore-origins-of-ingredients-origins-are-100-percent-unknown</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/ecoscore-production-system-no-label">7883 products with ecoscore-production-system-no-label</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/brands/lidl/data-quality-errors/no-packaging-data">6406 products with no-packaging-data</a>
        </li>
    </ul>
    """  # noqa: E501  # allow long lines
    # assert html separately to have better output in case of error
    assert first_element["text_element"]["html"] == tidy_html(expected_text)
    # now replace it for concision of output
    first_element["text_element"]["html"] = "ok"
    assert result == {
        "Quality": {
            "elements": [
                {
                    "element_type": "text",
                    "text_element": {
                        "html": "ok",
                        "source_text": "Data-quality issues",
                        "source_url": "https://world.openfoodfacts.org/facets/brands/lidl/"
                        + "data-quality-errors",
                    },
                }
            ],
            "title_element": {"title": "Data-quality issues related to brand lidl"},
        }
    }


async def test_data_quality_kp_with_all_tags(monkeypatch):
    """test_data_quality_kp_with_all_tags"""
    expected_url = (
        "https://world.openfoodfacts.org/facets/categories/beers/brands"
        "/budweiser/data-quality-errors.json"
    )
    json_content = {
        "count": 24,
        "tags": [
            {
                "id": "en:alcoholic-beverages-category-without-alcohol-value",
                "known": 0,
                "name": "alcoholic-beverages-category-without-alcohol-value",
                "products": 13,
                "url": "https://world.openfoodfacts.org/facets/categories/beers/"
                "data-quality-errors/alcoholic-beverages-category-without-alcohol-value",
                # noqa: E501  # allow long lines
            },
            {
                "id": "en:ecoscore-production-system-no-label",
                "known": 0,
                "name": "ecoscore-production-system-no-label",
                "products": 13,
                "url": "https://world.openfoodfacts.org/facets/categories/beers/"
                "data-quality-errors/ecoscore-production-system-no-label",
                # noqa: E501  # allow long lines
            },
            {
                "id": "en:ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "known": 0,
                "name": "ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                "products": 12,
                "url": "https://world.openfoodfacts.org/facets/categories/beers/data-quality-"
                "errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown",
                # noqa: E501  # allow long lines
            },
        ],
    }

    monkeypatch.setattr(
        aiohttp.ClientSession,
        "get",
        mock_async_get_factory(expected_url, json_content=json_content),
    )
    result = await KnowledgePanels(
        facet="category", value="beers", sec_facet="brand", sec_value="budweiser"
    ).data_quality_kp()
    first_element = result["Quality"]["elements"][0]
    first_element["text_element"]["html"] = tidy_html(first_element["text_element"]["html"])
    expected_text = """
    <ul>
        <p>The total number of issues are <b>24</b></p>
        <li>
            <a href="https://world.openfoodfacts.org/facets/categories/beers/data-quality-errors/alcoholic-beverages-category-without-alcohol-value">13 products with alcoholic-beverages-category-without-alcohol-value</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/categories/beers/data-quality-errors/ecoscore-production-system-no-label">13 products with ecoscore-production-system-no-label</a>
        </li>
        <li>
            <a href="https://world.openfoodfacts.org/facets/categories/beers/data-quality-errors/ecoscore-origins-of-ingredients-origins-are-100-percent-unknown">12 products with ecoscore-origins-of-ingredients-origins-are-100-percent-unknown</a>
        </li>
    </ul>
    """  # noqa: E501  # allow long lines
    # assert html separately to have better output in case of error
    assert first_element["text_element"]["html"] == tidy_html(expected_text)
    # now replace it for concision of output
    first_element["text_element"]["html"] = "ok"
    assert result == {
        "Quality": {
            "elements": [
                {
                    "element_type": "text",
                    "text_element": {
                        "html": "ok",
                        "source_text": "Data-quality issues",
                        "source_url": "https://world.openfoodfacts.org/facets/categories/beers/"
                        + "brands/budweiser/data-quality-errors",
                        # noqa: E501
                    },
                }
            ],
            "title_element": {
                "title": "Data-quality issues related to category beers brand budweiser"
            },
        }
    }


@pytest.fixture(autouse=True)
def clear_quality_cache():
    off.global_quality.cache_clear()
    yield
    off.global_quality.cache_clear()


@pytest.fixture
def quality_get(mocker):
    get = mocker.patch.object(aiohttp.ClientSession, "get")
    get.return_value.__aenter__.return_value.json.return_value = {
        "count": 0,
        "tags": [],
    }
    return get


async def test_unfiltered_quality_cache(quality_get):
    for _ in range(3):
        result = await KnowledgePanels(facet="category").data_quality_kp()
        assert result is not None
        assert "Quality" in result

    quality_get.assert_called_once_with(
        "https://world.openfoodfacts.org/facets/data-quality-errors.json"
    )


async def test_quality_cache_invalidation(quality_get):
    url = "https://world.openfoodfacts.org"

    await off.data_quality(url, "facets")
    await off.data_quality(url, "facets")
    assert quality_get.call_count == 1

    await off.global_quality_refresh()

    await off.data_quality(url, "facets")
    assert quality_get.call_count == 2


async def test_filtered_quality_requests_remain_uncached(quality_get):
    url = "https://world.openfoodfacts.org"

    for _ in range(3):
        await off.data_quality(url, "facets/brands/lidl")

    assert quality_get.call_count == 3


async def test_quality_cache_separates_source_urls(quality_get):
    world = "https://world.openfoodfacts.org"
    country = "https://fr-en.openfoodfacts.org"

    for url in (world, country, world, country):
        await off.data_quality(url, "facets")

    assert quality_get.call_count == 2
    assert [call.args[0] for call in quality_get.call_args_list] == [
        f"{world}/facets/data-quality-errors.json",
        f"{country}/facets/data-quality-errors.json",
    ]


@pytest.mark.parametrize(
    "invalid_payload",
    [
        {"error": "Service unavailable"},
        {"count": 0},
        {"tags": []},
        None,
    ],
)
async def test_invalid_quality_response_is_not_cached(quality_get, invalid_payload):
    url = "https://world.openfoodfacts.org"
    valid_payload = {"count": 0, "tags": []}

    response = quality_get.return_value.__aenter__.return_value
    response.json.side_effect = [invalid_payload, valid_payload]
    response.status = 503

    with pytest.raises(ValueError, match="Invalid data-quality response: HTTP 503"):
        await off.data_quality(url, "facets")

    response.status = 200
    result = await off.data_quality(url, "facets")
    cached_result = await off.data_quality(url, "facets")

    assert result == cached_result
    assert quality_get.call_count == 2
