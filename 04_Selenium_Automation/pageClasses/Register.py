from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OpenCartRegisterPage:

    __FirstName="//input[@id='input-firstname']"
    __LastName="//input[@id='input-lastname']"
    __Email="//input[@id='input-email']"
    __PWD="//input[@id='input-password']"
    __Newsletter="//input[@id='input-newsletter']"
    __PrivacyPolicy="//input[@name='agree']"
    __Ctn="//button[text()='Continue']"
    __errorMsgFirstName="//div[@id='error-firstname']"
    __errorMsgLastName="//div[@id='error-lastname']"
    __errorMsgEmail="//div[@id='error-email']"
    __errorMsg = "//div[@id='alert']"
    __errorMsgPassword="//div[@id='error-password']"


    def __init__(self, driver):
        self.driver = driver


    def enterFirstName(self,FirstNameValue):
        self.driver.find_element(By.XPATH,self.__FirstName).send_keys(FirstNameValue)

    def enterLastName(self,LastNameValue):
        self.driver.find_element(By.XPATH,self.__LastName).send_keys(LastNameValue)

    def enterEmail(self,EmailValue):
        self.driver.find_element(By.XPATH,self.__Email).send_keys(EmailValue)

    def enterPassword(self,PasswordValue):
        self.driver.find_element(By.XPATH,self.__PWD).send_keys(PasswordValue)

    def clickOnNewsletter(self):
        self.driver.find_element(By.XPATH,self.__Newsletter).click()

    def clickOnPrivacyPolicy(self):
        self.driver.find_element(By.XPATH,self.__PrivacyPolicy).click()

    def clickOnCtn(self):
        self.driver.find_element(By.XPATH,self.__Ctn).click()

    def getFirstNameErrorMsg(self):
        actErrormsgforFirstName=self.driver.find_element(By.XPATH,self.__errorMsgFirstName).text
        return actErrormsgforFirstName

    def getLastNameErrorMsg(self):
        actErrormsgforLastName=self.driver.find_element(By.XPATH,self.__errorMsgLastName).text
        return actErrormsgforLastName

    def getEmailErrorMsg(self):
        actErrormsgforEmail=self.driver.find_element(By.XPATH,self.__errorMsgEmail).text
        return actErrormsgforEmail

    def getPasswordErrorMsg(self):
        actErrormsgforPassword=self.driver.find_element(By.XPATH,self.__errorMsgPassword).text
        return actErrormsgforPassword

    def getContinueButton(self):
        return self.driver.find_element(By.XPATH,self.__Ctn)

    def getNewsletter(self):
        return self.driver.find_element(By.XPATH,self.__Newsletter)

    def getPrivacyPolicy(self):
        return self.driver.find_element(By.XPATH,self.__PrivacyPolicy)

    def getErroMsgInvalidEmail(self):
        element = WebDriverWait(self.driver, 10).until(
            lambda driver: (
                driver.find_element(By.XPATH, self.__errorMsg)
                if "Warning: E-Mail Address is already registered!"
                   in driver.find_element(By.XPATH, self.__errorMsg).text
                else False
            )
        )

        return element.text.strip()


    def getErroMsgPrivacyPolicy(self):
        element = WebDriverWait(self.driver, 10).until(
            lambda driver: (
                driver.find_element(By.XPATH, self.__errorMsg)
                if "Warning: You must agree to the Privacy Policy!"
                   in driver.find_element(By.XPATH, self.__errorMsg).text
                else False
            )
        )

        return element.text.strip()

    def isPrivacyPolicySelected(self):
        result = self.driver.find_element(By.XPATH, self.__PrivacyPolicy).is_selected()
        return not result