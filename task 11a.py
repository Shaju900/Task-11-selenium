# import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    # options=Options()
    # options.add_argument("--headless=new")
    # options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)


@pytest.mark.smoke
def test_title_validation(driver, wait):
    assert "HCL GUVI" in driver.title


@pytest.mark.sanity
def test_error_in_title(driver, wait):
    assert "error" not in driver.title


@pytest.mark.smoke
def test_title_not_empty(driver):
    assert driver.title != ""


@pytest.mark.smoke
def test_url_validation(driver, wait):
    assert "guvi" in driver.current_url


@pytest.mark.smoke
def test_url_not_empty(driver, wait):
    assert driver.current_url != ""


@pytest.mark.smoke
def test_url_have_https(driver, wait):
    assert driver.current_url.startswith("https://")


@pytest.mark.sanity
def test_element_visibility(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    email = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    password = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password']")))
    assert email.is_displayed()
    assert password.is_displayed()


@pytest.mark.sanity
def test_container_images_visiblity(driver, wait):
    images = driver.find_elements(By.CLASS_NAME, "carousel-item")
    for image in images:
        assert image.is_displayed()


@pytest.mark.sanity
def test_page_source_404(driver, wait):
    driver.find_element(By.TAG_NAME, "body")
    assert "404" not in driver.title and "not found" not in driver.title.lower()


@pytest.mark.sanity
def test_invalid_parameter_in_url(driver, wait):
    assert "error" not in driver.title and "not found" not in driver.title.lower()


@pytest.mark.functional
def test_valid_credential_login(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.send_keys("umashankarm15071993@gmail.com")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password']")))
    password = driver.find_element(By.XPATH, "//input[@type='password']")
    password.send_keys("Testing@123")
    driver.find_element(By.ID, "login-btn").click()
    assert "guvi.in" in driver.current_url


@pytest.mark.functional
def test_invalid_credential_login(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.send_keys("shajua900@gmail.com")
    error_msg = driver.find_element(By.CLASS_NAME, "invalid-feedback").text
    assert "Oh! No profile exists with this Email ID." in error_msg


@pytest.mark.functional
def test_empty_fields_login(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.clear()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password']")))
    password = driver.find_element(By.XPATH, "//input[@type='password']")
    password.clear()
    driver.find_element(By.ID, "login-btn").click()
    assert "invalid-feedback" in driver.page_source


@pytest.mark.functional
def test_only_email_field_empty(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.clear()
    password = driver.find_element(By.XPATH, "//input[@type='password']")
    password.send_keys("Testing@123")
    driver.find_element(By.ID, "login-btn").click()
    border_color = email.value_of_css_property("border-color")
    assert border_color != "rgb(0, 0, 0)"


@pytest.mark.functional
def test_only_password_field_empty(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.send_keys("shajua900@gmail.com")
    password = driver.find_element(By.XPATH, "//input[@type='password']")
    password.clear()
    driver.find_element(By.ID, "login-btn").click()
    border_color = password.value_of_css_property("border-color")
    assert border_color != "rgb(0, 0, 0)"


@pytest.mark.sanity
def test_forget_password_link(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "forgot-password-link")))
    driver.find_element(By.CLASS_NAME, "forgot-password-link").click()
    assert "forgot-password" in driver.current_url


@pytest.mark.sanity
def test_forgot_password_visibility(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "forgot-password-link")))
    forget_pass = driver.find_element(By.CLASS_NAME, "forgot-password-link")
    assert forget_pass.is_displayed()


@pytest.mark.functional
def test_loggedin_checkbox_enabled(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']")))
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    assert checkbox.is_enabled()


@pytest.mark.functional
def test_loggedin_checkbox_clickable(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']")))
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    checkbox.click()
    assert checkbox.is_selected()


@pytest.mark.functional
def test_loggedin_checkbox_unselectable(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']")))
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    checkbox.click()
    checkbox.click()
    assert not checkbox.is_selected()


@pytest.mark.functional
def test_loggedin_checkbox_default_state(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']")))
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    assert not checkbox.is_selected()


@pytest.mark.functional
def test_loggedin_checkbox_functionality(driver, wait):
    driver.find_element(By.ID, "login-btn").click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    email = driver.find_element(By.XPATH, "//input[@type='email']")
    email.send_keys("shajua8001@gmail.com")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password']")))
    password = driver.find_element(By.XPATH, "//input[@type='password']")
    password.send_keys("Testing@123")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']")))
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    checkbox.click()
    driver.find_element(By.ID, "login-btn").click()
    assert "guvi.in" in driver.current_url


######### Report link
file: // / C: / Users / Admin / OneDrive / Desktop / new / Reports.html?sort = result