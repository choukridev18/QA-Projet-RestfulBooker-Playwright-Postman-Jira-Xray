import pytest
from playwright.sync_api import Page
from pages.admin_page import AdminPage


def test_connexion_admin_valide(page: Page):
    ap = AdminPage(page)
    ap.navigate()
    ap.click_admin()
    ap.login("admin", "password")
    assert ap.is_on_admin_dashboard()


def test_connexion_admin_invalide(page: Page):
    ap = AdminPage(page)
    ap.navigate()
    ap.click_admin()
    ap.login("admin", "mauvais_password")
    assert ap.get_error_message() == "Invalid credentials"
