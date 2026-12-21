"""Test fixtures for the Mock Climate integration."""

import pytest


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable loading of the mock_climate custom integration in tests."""
    yield
