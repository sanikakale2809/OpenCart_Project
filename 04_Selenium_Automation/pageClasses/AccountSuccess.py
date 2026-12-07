from selenium.webdriver.common.by import By

class OpenCartAccountSuccessPage:

    __RegisterLogoText="//h1"
    __Regmsg="//p[contains(text(),'Congratulations!')]"
    __Ctn="//a[text()='Continue']"


    def __init__(self,driver):
        self.driver = driver

    def getRegisterLogoText(self):
        actRegisterLogoText=self.driver.find_element(By.XPATH,self.__RegisterLogoText).text
        return actRegisterLogoText


    def getRegisterSuccessMsg(self):
        actRegisterSuccessMsg=self.driver.find_element(By.XPATH,self.__Regmsg).text
        return actRegisterSuccessMsg

    def getCtnBtn(self):
        return self.driver.find_element(By.XPATH,self.__Ctn).text

    def clickonBtn(self):
        self.driver.find_element(By.XPATH,self.__Ctn).click()
