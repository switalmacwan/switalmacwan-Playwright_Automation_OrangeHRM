import re
import pytest
import os
import time

from ..page_objects.loging_page.login_page import LoginPage
from ..page_objects.admin_page.add_user import AddUser
from ..page_objects.admin_page.job_title import JobTitle
from ..utilities.util_tools import Utils
from playwright.sync_api import Page, sync_playwright, expect


@pytest.mark.usefixtures("page_fixture")
class TestOrangeHRMWebsite:

    @pytest.fixture(autouse=True)
    def setup(self, page_fixture):
        self.page = page_fixture
        self.lp = LoginPage(self.page)
        self.ad = AddUser(self.page)
        self.jb = JobTitle(self.page)
        self.util = Utils()
        self.data_file_path = os.path.join(os.getcwd(), "resource_data/test_input_data.json")
        self.data = self.util.read_json(self.data_file_path)

    def test_login_to_hrm_website(self, request):
        self.lp.log.info(f"Test Name: {request.node.name}")
        self.lp.login_to_hrm_website(user_name = 'Admin', pass_value = 'admin123')
        expect(self.lp.get_dashboard_heading()).to_be_visible()

    def test_admin_verify_operations(self, request):
        self.ad.log.info(f"Test Name: {request.node.name}")
        self.ad.navigate_to_admin_page()
        expect(self.ad.get_admin_heading()).to_be_visible()
        self.ad.add_user_operation(user_role = self.data['AdminPage']['AddUser']['user_role'], 
                                   user_status = self.data['AdminPage']['AddUser']['user_status'], 
                                   emp_name = self.data['AdminPage']['AddUser']['employee_name'],
                                       username = self.data['AdminPage']['AddUser']['emp_username'],
                                       password = self.data['AdminPage']['AddUser']['password'],
                                       conf_pass = self.data['AdminPage']['AddUser']['password'])
            
    time.sleep(5)

    def test_add_job_title_and_verify(self, request):
        self.jb.log.info(f"Test Name: {request.node.name}")
        self.jb.navigate_to_job_title_page()