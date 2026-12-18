import time
import pytest

from Utility.Utility import CommonFunction
from pageClasses.Login import OpenCartLoginPage
from pageClasses.NewsletterSubscription import OpenCartNewsletterPage
from pageClasses.AccountPage import OpenCartAccountPage
from pageClasses.Home import OpenCartHomePage



class TestLogin:
    logger = CommonFunction.loggen()

    def test_001(self, setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(9,2))
        self.logger.info("-----Entered Email Address-----")
        login.enterPassword(CommonFunction.getDataFromExcel(9,3))
        self.logger.info("-----Entered Password-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")


        account = OpenCartAccountPage(driver)
        actMyAccountText = account.gettextMyAccount()
        expectedMyAccountText = CommonFunction.getDataFromExcel(9,4)

        if expectedMyAccountText == actMyAccountText:
            self.logger.info("----------expected My Account Text and Act My Account Test is matched")
            print("Test Case Passed:Account Successfully Logged In")
            assert True
        else:
             self.logger.info("----------expected My Account Text and Act My Account Test is not matched")
             print("Test Case Failed:Account not  Logged In")
             CommonFunction.captureSS(driver,"test_001")
             assert False


    def test_002(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(10,2))
        self.logger.info("-----Entered Email Address-----")
        login.enterPassword(CommonFunction.getDataFromExcel(10,3))
        self.logger.info("-----Entered Password-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(10,4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver,"test_002")
            assert False



    def test_003(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(11,2))
        self.logger.info("-----Entered Email Address-----")
        login.enterPassword(CommonFunction.getDataFromExcel(11,3))
        self.logger.info("-----Entered Password-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(11,4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver,"test_003")
            assert False


    def test_004(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        self.logger.info("-----Leave Email Blank-----")
        self.logger.info("-----Leave Password Blank-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(12, 4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver, "test_004")
            assert False


    def test_005(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        self.logger.info("-----Leave Email Blank-----")
        login.enterPassword(CommonFunction.getDataFromExcel(13,3))
        self.logger.info("-----Entered Password-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(11,4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver,"test_005")
            assert False


    def test_006(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(14,2))
        self.logger.info("-----Entered Email Address-----")
        self.logger.info("-----Leave Password Blank-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(14,4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver,"test_006")
            assert False

    def test_007(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(15,2))
        self.logger.info("-----Entered Email Address-----")
        login.enterPassword(CommonFunction.getDataFromExcel(15,3))
        self.logger.info("-----Entered Password-----")
        actPasswordType = login.getPasswordAtr()
        expectedPasswordType = "password"

        if expectedPasswordType == actPasswordType:
            self.logger.info("----------Password Masking is Working")
            print("Test Case Passed: Password Masking is Working")
            assert True
        else:
            self.logger.info("----------Password Masking is Not Working")
            print("Test Case Failed: Password Masking is Not Working")
            CommonFunction.captureSS(driver, "test_007")
            assert False


    def test_008(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        home.ClickOnLogin()
        self.logger.info("-----Click On Login-----")

        login = OpenCartLoginPage(driver)
        login.enterEmailAddress(CommonFunction.getDataFromExcel(16,2))
        self.logger.info("-----Entered Email Address-----")
        login.enterPassword(CommonFunction.getDataFromExcel(16,3))
        self.logger.info("-----Entered Password-----")
        login.clickLgnBtn()
        self.logger.info("-----Click On Login Button-----")

        actErrorMsg = login.getErroMsg()
        expectedMyAccountText = CommonFunction.getDataFromExcel(16,4)

        if expectedMyAccountText == actErrorMsg:
            self.logger.info("----------expected Error Msg and Act Error Msg  is matched")
            print("Test Case Passed:Error Msg and Act Error Msg is matched")
            assert True
        else:
            self.logger.info("----------expected Error Msg and Act Error Msg is not matched")
            print("Test Case Failed:Error Msg and Act Error Msg is not matched")
            CommonFunction.captureSS(driver,"test_007")
            assert False




