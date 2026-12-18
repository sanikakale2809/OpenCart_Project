from selenium.webdriver.common.by import By


class OpenCartHomePage:

     __MyAccount="//span[text()='My Account']"
     __REG="//a[text()='Register']"
     __LGN = "//a[text()='Login']"

     def __init__(self,driver):
          self.driver=driver



     def ClickOnMyAccount(self):
          self.driver.find_element(By.XPATH,self.__MyAccount).click()

     def ClickOnRegister(self):
          self.driver.find_element(By.XPATH,self.__REG).click()

     def ClickOnLogin(self):
          self.driver.find_element(By.XPATH,self.__LGN).click()