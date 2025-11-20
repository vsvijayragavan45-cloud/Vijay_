import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import pandas
import fileinput


class Login:
    textbox_username = '//*[@type="email"]'
    textbox_password = '//*[@name="Password"]'
    button_login_xpath = "//button[text()='Log in']"
    button_logout_xpath = "//span[text()='Log out']"

    def __init__(self,driver):
        self.driver = driver

    def setusername(self,username):
        self.driver.find_element(By.XPATH, self.textbox_username).clear()
        self.driver.find_element(By.XPATH, self.textbox_username).send_keys(username)

    def setpassword(self,password):
        self.driver.find_element(By.XPATH, self.textbox_password).clear()
        self.driver.find_element(By.XPATH, self.textbox_password).send_keys(password)

    def clicklogin(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()

    def clicklogout(self):
        self.driver.find_element(By.XPATH, self.button_logout_xpath).click()
