import pytest
import logging
import os
import requests


def pytest_configure(config):
    """
    Configura o sistema de logs de maneira compatível com o Pytest.
    Remove handlers anteriores e cria novos.
    """

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(log_dir, "test_run.log")

    # Remove qualquer handler existente
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    # Cria novo logger raiz
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, mode="w"),
            logging.StreamHandler()
        ]
    )

    logging.info("=== Test Execution Started ===")


@pytest.fixture(scope="session")
def logger():
    """Retorna o logger padrão configurado."""
    return logging.getLogger()


@pytest.fixture(scope="session")
def base_url():
    return "https://api.thingspeak.com/channels/3096127"


@pytest.fixture
def get_request(logger):
    """
    Wrapper GET com logs sempre registrados.
    """
    def _get(url, params=None):
        logger.info(f"GET → {url} | params={params}")

        response = requests.get(url, params=params)

        logger.info(
            f"Response ← {response.status_code} | "
            f"{len(response.content)} bytes"
        )

        return response

    return _get