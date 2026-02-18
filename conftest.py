import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):

    parser.addoption(
        '--language',
        action='store',
        default=None,
        help='Выберите язык: например, --language=es или --language=fr'
    )

@pytest.fixture(scope="function")
def browser(request):

    # Получаем параметр language из командной строки
    user_language = request.config.getoption("language")
    
    # Создаем опции браузера
    options = Options()
    options.add_experimental_option(
        'prefs', {'intl.accept_languages': user_language}
    )

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()