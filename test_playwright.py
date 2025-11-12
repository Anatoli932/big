from playwright.sync_api import Page
import time

def test_oxygen_content(page: Page):

    # Открываем Wikipedia
    page.goto("https://ru.wikipedia.org")
    # Вводим "Земля" и ищем
    page.fill("input[name='search']", "Земля")
    ##### дописать или time.sleep, или написать ожидание появления выпадающего списка
    time.sleep(1)
    page.press("input[name='search']", "Enter")
        # Ждём загрузки страницы
    page.wait_for_load_state()

    # Проверка содержания кислорода
    content = page.inner_text("body")
    assert "20,95\xa0%" in content, "Кислород в атмосфере не равен 20,95%"

def test_negative_search(page: Page):

    # Открываем Wikipedia
    page.goto("https://ru.wikipedia.org")
        # Вводим несуществующий запрос
    page.fill("input[name='search']", "бздырькон")
    ##### дописать или time.sleep, или написать ожидание появления выпадающего списка
    time.sleep(1)
    page.press("input[name='search']", "Enter")
    page.wait_for_load_state()

    # Проверка, что отображается сообщение об ошибке
    assert "Соответствий запросу не найдено" in page.inner_text("body")
