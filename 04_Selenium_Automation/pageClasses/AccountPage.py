from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OpenCartAccountPage:

    __newsletter="//a[text()='Subscribe / unsubscribe to newsletter']"
    __LogOut = "/html/body/main/div[2]/div/aside/div/a[13]"
    __textMyAccount="//div[@id='content']//h2"

    def __init__(self, driver):
        self.driver = driver


    def clickNewsletter(self):
        self.driver.find_element(By.XPATH,self.__newsletter).click()


    def getNewsletterlink(self):
        return self.driver.find_element(By.XPATH,self.__newsletter)


    def getLogoutBtn(self):
        return self.driver.find_element(By.XPATH, self.__LogOut)


    def clickOnLogout(self):
        self.driver.find_element(By.XPATH, self.__LogOut).click()

    def gettextMyAccount(self):

        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, self.__textMyAccount)
            )
        )

        return element.text.strip()


