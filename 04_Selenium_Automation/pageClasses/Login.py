from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

class OpenCartLoginPage:

    __EmailAddress = "//input[@id='input-email']"
    __Password = "//input[@id='input-password']"
    __LgnBtn="//button[text()='Login']"
    __FrgLink="//a[text()='Forgotten Password']"
    __ErrorMsg="/html/body/div/dirv"


    def __init__(self, driver):
        self.driver = driver


    def enterEmailAddress(self,EmailValue):
        self.driver.find_element(By.XPATH, self.__EmailAddress).send_keys(EmailValue)

    def enterPassword(self,PasswordValue):
        self.driver.find_element(By.XPATH, self.__Password ).send_keys(PasswordValue)

    def getPasswordAtr(self):
        actPasswordType = self.driver.find_element(By.XPATH, self.__Password).get_attribute("type")
        return actPasswordType

    def clickLgnBtn(self):
        self.driver.find_element(By.XPATH, self.__LgnBtn).click()

    def clickFrgLink(self):
        self.driver.find_element(By.XPATH, self.__FrgLink).click()

    def getErroMsg(self):
        element = WebDriverWait(self.driver, 10).until(
            lambda driver: (
                driver.find_element(By.XPATH, self.__ErrorMsg)
                if "Warning: No match for E-Mail Address and/or Password."
                   in driver.find_element(By.XPATH, self.__ErrorMsg).text
                else False
            )
        )

        return element.text.strip()