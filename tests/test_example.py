from pages.home_page import HomePage

def test_has_title(page):
    home = HomePage(page)
    home.goto()
    home.expect_title()

def test_get_started_link(page):
    home =HomePage(page)
    home.goto()
    home.click_get_started()
    home.expect_installation_heading()
   
