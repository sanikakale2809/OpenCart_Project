from selenium.webdriver.common.by import By

class OpenCartNewsletterPage:

    __SubCheckbox="//input[@id='input-newsletter']"
    __backBtn="//a[text()='Back']"

    def __init__(self, driver):
        self.driver = driver

    def isNewsletterYesSelected(self):
       result= self.driver.find_element(By.XPATH,self.__SubCheckbox).is_selected()
       return result

    def isNewsletterNoSelected(self):
        result= self.driver.find_element(By.XPATH,self.__SubCheckbox).is_selected()
        return not result

    def clickbackBtn(self):
        self.driver.find_element(By.XPATH,self.__backBtn).click()

