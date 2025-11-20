import time
import pytest
from selenium import webdriver
from PageObjects.Login_Page import Login
from Utilities.readproperties import ReadConfig

class Test_001_Login:
    Base_url = ReadConfig.getapplicationURL()
    username = ReadConfig.username()
    password = ReadConfig.password()

    def test_home_page_Title(self,setup):
        self.driver = setup
        self.driver.get(self.Base_url)
        time.sleep(5)
        act_Title = self.driver.title
        time.sleep(2)
        print(self.driver.title)
        self.driver.close()
        if act_Title == 'nopCommerce demo store. Login':
            assert True
        else:
            assert False

    def test_Login_page(self,setup):
        self.driver = setup
        self.driver.get(self.Base_url)
        self.lp = Login(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        time.sleep(5)
        self.lp.clicklogin()
        time.sleep(5)
        act_Title = self.driver.title

        if act_Title == 'admin-demo.nopcommerce.com':
            assert True
        else:
            pass

        self.driver.close()







