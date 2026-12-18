import logging
from datetime import datetime
import configparser
# from pathlib import Path
import openpyxl
from selenium.webdriver.common.action_chains import ActionChains

class CommonFunction:

    # Author Name: Sanika
    # This method is used to capture the screenshot of the current page and save it in the Screenshots folder with the test name and current date & time.
    @staticmethod
    def captureSS(driver,test_name):
        # Current date & time
        current_time=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        #Screenshot file name
        screenshot_path = f".\\Screenshots\\{test_name}_{current_time}.png"

        driver.save_screenshot(screenshot_path)
        print("Screenshot captured successfully")


    @staticmethod
    def getAppCred(key):
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        value = config.get("App_Credentials", key)
        return value

    @staticmethod
    def getAppUrl():
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        url = config.get("App_Credentials", "URL")
        return url

    @staticmethod
    def getAppFN():
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        value = config.get("App_Credentials", "First Name")
        return value

    @staticmethod
    def getAppLN():
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        value = config.get("App_Credentials", "Last Name")
        return value

    @staticmethod
    def getAppEA():
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        value = config.get("App_Credentials", "Email Address")
        return value

    @staticmethod
    def getAppPWD():
        config = configparser.RawConfigParser()
        config.read(".\\Configuration\\config.ini")
        value = config.get("App_Credentials", "Password")
        return value

    @staticmethod
    def loggen():
        # Generate filename with current date & time -> convert to string

        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f".\\Logs\\OpenCart{current_time}.log"

        #The f stands for formatted string literal (also called an f-string)

        logging.basicConfig(filename=log_filename,
                            format='%(asctime)s: %(levelname)s: %(message)s',
                            datefmt="%Y-%m-%d %H:%M:%S",
                            force=True)
        logger=logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

    @staticmethod
    def getDataFromExcel(rowIndex, colIndex):
        workbook = openpyxl.load_workbook(
            "C:\\Users\\Bhavesh\\Sanika\\OpenCart_Project\\04_Selenium_Automation\\TestData\\OpenCart.xlsx")
        sheet = workbook['Sheet1']

        cellValue = sheet.cell(rowIndex, colIndex).value
        return cellValue


    @staticmethod
    def scrollToElement(driver, element):
        actions = ActionChains(driver)
        actions.scroll_to_element(element).perform()