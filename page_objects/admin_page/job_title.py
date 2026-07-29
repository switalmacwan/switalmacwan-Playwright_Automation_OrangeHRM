
import re
from page_objects.common.base_page import BasePage

class JobTitle(BasePage):
    def __init__(self, page):
        super().__init__()
        self.page = page
    
    def navigate_to_job_title_page(self):
        self.page.locator("//span[normalize-space()='Job']//parent::li").click()
        self.page.locator("//a[normalize-space()='Job Titles']").click()