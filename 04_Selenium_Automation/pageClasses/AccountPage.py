from selenium.webdriver.common.by import By

class OpenCartAccountPage:

    __newsletter="//a[text()='Subscribe / unsubscribe to newsletter']"

    def __init__(self, driver):
        self.driver = driver


    def clickNewsletter(self):
        self.driver.find_element(By.XPATH,self.__newsletter).click()


    def getNewsletterlink(self):
        return self.driver.find_element(By.XPATH,self.__newsletter)



