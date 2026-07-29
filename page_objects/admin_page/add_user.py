import re
from page_objects.common.base_page import BasePage

class AddUser(BasePage):
    def __init__(self, page):
        super().__init__()
        self.page = page

    def navigate_to_admin_page(self):
        self.page.get_by_role("link", name="Admin").click()

    def get_admin_heading(self):
        return self.page.get_by_role("heading", name = re.compile("User Management"))
    
    def click_to_add_user_button(self):
        self.page.get_by_text("Add").click()

    def select_user_role(self, user_role):
        self.page.locator("//label[text()='User Role']//parent::div//following-sibling::div//div[contains(text(), 'Select')]").click()
        self.page.locator(f"//div[@role='listbox']//*[contains(text(), '{user_role}')]").click()
    
    def select_user_status(self, user_status):
        self.page.locator("//label[text()='Status']//parent::div//following-sibling::div//div[contains(text(), 'Select')]").click()
        self.page.locator(f"//div[@role='listbox']//*[contains(text(), '{user_status}')]").click()
    
    def select_employee(self, emp_name):
        self.page.get_by_placeholder(re.compile("Type for hints")).fill(emp_name)
        self.page.locator(f"//*[contains(text(), '{emp_name}')]").click()

    def add_user_operation(self, user_role, user_status, emp_name, username, password, conf_pass):
        self.click_to_add_user_button()
        self.select_user_role(user_role)
        self.select_user_status(user_status)
       
