import time
import pytest

from Utility.Utility import CommonFunction
from pageClasses.NewsletterSubscription import OpenCartNewsletterPage
from pageClasses.AccountPage import OpenCartAccountPage
from pageClasses.AccountSuccess import  OpenCartAccountSuccessPage
from pageClasses.Home import OpenCartHomePage
from pageClasses.Register import OpenCartRegisterPage

class TestRegister:
    logger = CommonFunction.loggen()
    def test_001_RegistrationWithMandatoryFields(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)
        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        register.enterFirstName(CommonFunction.getDataFromExcel(1,2))
        self.logger.info("-----Entered First Name-----")
        time.sleep(2)
        register.enterLastName(CommonFunction.getDataFromExcel(1,3))
        self.logger.info("-----Entered Last Name-----")
        time.sleep(2)
        register.enterEmail(CommonFunction.getDataFromExcel(1,4))
        self.logger.info("-----Entered Email-----")
        time.sleep(2)
        register.enterPassword(CommonFunction.getDataFromExcel(1,5))
        self.logger.info("-----Entered Password-----")
        time.sleep(2)
        element = register.getPrivacyPolicy()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Privacy Policy-----")
        register.clickOnPrivacyPolicy()
        self.logger.info("-----Click On Privacy Policy Button-----")
        time.sleep(2)
        element = register.getContinueButton()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Continue Button-----")
        register.clickOnCtn()
        self.logger.info("-----Click On Continue Button-----")
        time.sleep(5)


        AccSuccess = OpenCartAccountSuccessPage(driver)
        actRegisterLogo=AccSuccess.getRegisterLogoText()
        expRegisterLogo=CommonFunction.getDataFromExcel(1,6)

        if expRegisterLogo==actRegisterLogo:
            self.logger.info("-----Register Page Logo is Match -----")
            assert True
        else:
            self.logger.info("-----Register Page Logo is not Match -----")
            CommonFunction.captureSS(driver,"test_RegisterationMandatoryFields")
            assert False

        print("Actual Register Page logo:",actRegisterLogo)
        print("Exp Register Page logo:",expRegisterLogo)


        actRegisterSuccessMsg=AccSuccess.getRegisterSuccessMsg()
        expRegisterSuccessMsg=CommonFunction.getDataFromExcel(1,7)

        if expRegisterSuccessMsg==actRegisterSuccessMsg:
            self.logger.info("-----Account Successfully Registered-----")
            assert True
        else:
            self.logger.info("-----Account Successfully Not Registered-----")
            CommonFunction.captureSS(driver, "test_RegisterationMandatoryFields")
            assert False


        print("Actual Register Success Message:",actRegisterSuccessMsg)
        print("Exp Register Success Message:",expRegisterSuccessMsg)

    def test_002_MandatoryFieldValidationMessages(self, setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)

        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        element = register.getContinueButton()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Continue Button-----")
        register.clickOnCtn()
        self.logger.info("-----Click On Continue Button-----")
        time.sleep(5)

        # First Name Validation
        actErrorforFirstName = register.getFirstNameErrorMsg()
        expErrorforFirstName = CommonFunction.getDataFromExcel(2,2)

        if actErrorforFirstName == expErrorforFirstName:
            self.logger.info("First Name Error Message Matched")
            assert True
        else:
            self.logger.info("First Name Error Message Not Matched")
            CommonFunction.captureSS(driver, "FirstNameError")
            assert False

        # Last Name Validation
        actErrorforLastName = register.getLastNameErrorMsg()
        expErrorforLastName = CommonFunction.getDataFromExcel(2,3)

        if actErrorforLastName == expErrorforLastName:
            self.logger.info("Last Name Error Message Matched")
            assert True
        else:
            self.logger.info("Last Name Error Message Not Matched")
            CommonFunction.captureSS(driver, "LastNameError")
            assert False

        # Email Validation
        actErrorforEmail = register.getEmailErrorMsg()
        expErrorforEmail = CommonFunction.getDataFromExcel(2,4)

        if actErrorforEmail == expErrorforEmail:
            self.logger.info("Email Error Message Matched")
            assert True
        else:
            self.logger.info("Email Error Message Not Matched")
            CommonFunction.captureSS(driver, "EmailError")
            assert False

        # Password Validation
        actErrorforPassword = register.getPasswordErrorMsg()
        expErrorforPassword =CommonFunction.getDataFromExcel(2,5)

        if actErrorforPassword == expErrorforPassword:
            self.logger.info("Password Error Message Matched")
            assert True
        else:
            self.logger.info("Password Error Message Not Matched")
            CommonFunction.captureSS(driver, "PasswordError")
            assert False

        actErrorMsgForPrivacyPolicy = register.getErroMsgPrivacyPolicy()
        expErrorMsgForPriacyPolicy = CommonFunction.getDataFromExcel(2, 6)

        if actErrorMsgForPrivacyPolicy == expErrorMsgForPriacyPolicy:
            self.logger.info("Privacy Policy Error Message Matched")
            print("Test Case Passed")
            assert True

        else:
            self.logger.info("Privacy PolicyError Message Not Matched")
            print("Actual Message:", actErrorMsgForPrivacyPolicy)
            print("Expected Message:", expErrorMsgForPriacyPolicy)
            assert False

    def test_003_RegisterNewsletterYes(self, setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)
        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        register.enterFirstName(CommonFunction.getDataFromExcel(3,2))
        self.logger.info("-----Entered the First Name-----")
        register.enterLastName(CommonFunction.getDataFromExcel(3,3))
        self.logger.info("-----Entered the Last Name-----")
        register.enterEmail(CommonFunction.getDataFromExcel(3,4))
        self.logger.info("-----Entered the Email Address-----")
        register.enterPassword(CommonFunction.getDataFromExcel(3,5))
        self.logger.info("-----Entered the Password-----")
        element = register.getNewsletter()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Newsletter link-----")
        register.clickOnNewsletter()
        self.logger.info("-----Click On Newsletter(ON)-----")
        element = register.getPrivacyPolicy()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Privacy Policy-----")
        register.clickOnPrivacyPolicy()
        self.logger.info("-----Click On Privacy Policy Button-----")
        element = register.getContinueButton()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Continue Button-----")
        register.clickOnCtn()
        self.logger.info("-----Click On Register Button-----")
        time.sleep(10)

        AccSuccess = OpenCartAccountSuccessPage(driver)
        actRegisterLogo=AccSuccess.getRegisterLogoText()
        expRegisterLogo=CommonFunction.getDataFromExcel(3,6)

        if expRegisterLogo==actRegisterLogo:
            self.logger.info("-----Register Page Logo is Match -----")
            assert True
        else:
            self.logger.info("-----Register Page Logo is not Match -----")
            CommonFunction.captureSS(driver,"test_RegisterationMandatoryFields")
            assert False

        print("Actual Register Page logo:",actRegisterLogo)
        print("Exp Register Page logo:",expRegisterLogo)


        actRegisterSuccessMsg=AccSuccess.getRegisterSuccessMsg()
        expRegisterSuccessMsg=CommonFunction.getDataFromExcel(3,7)

        if expRegisterSuccessMsg==actRegisterSuccessMsg:
            self.logger.info("-----Account Successfully Registered-----")
            assert True
        else:
            self.logger.info("-----Account Successfully Not Registered-----")
            CommonFunction.captureSS(driver, "test_RegisterationMandatoryFields")
            assert False


        print("Actual Register Success Message:",actRegisterSuccessMsg)
        print("Exp Register Success Message:",expRegisterSuccessMsg)

        AccSuccess.clickonBtn()
        self.logger.info("_______Click on Ctn button on Account Success page____")


        Account = OpenCartAccountPage(driver)
        element = Account.getNewsletterlink()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Newsletter link-----")
        Account.clickNewsletter()
        self.logger.info("-----Click On Newsletter Button-----")
        time.sleep(2)

        Newsletter = OpenCartNewsletterPage(driver)

        if Newsletter.isNewsletterYesSelected():
            self.logger.info("Newsletter Yes option is selected")
            print("Test Passed: Newsletter Yes option is selected")
            assert True

        else:
            self.logger.info("Newsletter Yes option is not selected")
            print("Test Failed: Newsletter Yes option is not selected")
            assert False


    def test_004_RegisterNewsletterNo(self, setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)
        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        register.enterFirstName(CommonFunction.getDataFromExcel(4,2))
        self.logger.info("-----Entered the First Name-----")
        register.enterLastName(CommonFunction.getDataFromExcel(4,3))
        self.logger.info("-----Entered the Last Name-----")
        register.enterEmail(CommonFunction.getDataFromExcel(4,4))
        self.logger.info("-----Entered the Email Address-----")
        register.enterPassword(CommonFunction.getDataFromExcel(4,5))
        self.logger.info("-----Entered the Password-----")
        element = register.getPrivacyPolicy()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Privacy Policy-----")
        register.clickOnPrivacyPolicy()
        self.logger.info("-----Click On Privacy Policy Button-----")
        element = register.getContinueButton()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Continue Button-----")
        register.clickOnCtn()
        self.logger.info("-----Click On Register Button-----")
        time.sleep(10)

        AccSuccess = OpenCartAccountSuccessPage(driver)
        actRegisterLogo=AccSuccess.getRegisterLogoText()
        expRegisterLogo=CommonFunction.getDataFromExcel(4,6)

        if expRegisterLogo==actRegisterLogo:
            self.logger.info("-----Register Page Logo is Match -----")
            assert True
        else:
            self.logger.info("-----Register Page Logo is not Match -----")
            CommonFunction.captureSS(driver,"test_RegisterationMandatoryFields")
            assert False

        print("Actual Register Page logo:",actRegisterLogo)
        print("Exp Register Page logo:",expRegisterLogo)


        actRegisterSuccessMsg=AccSuccess.getRegisterSuccessMsg()
        expRegisterSuccessMsg=CommonFunction.getDataFromExcel(4,7)

        if expRegisterSuccessMsg==actRegisterSuccessMsg:
            self.logger.info("-----Account Successfully Registered-----")
            assert True
        else:
            self.logger.info("-----Account Successfully Not Registered-----")
            CommonFunction.captureSS(driver, "test_RegisterationMandatoryFields")
            assert False


        print("Actual Register Success Message:",actRegisterSuccessMsg)
        print("Exp Register Success Message:",expRegisterSuccessMsg)

        AccSuccess.clickonBtn()
        self.logger.info("_______Click on Ctn button on Account Success page____")


        Account = OpenCartAccountPage(driver)
        element = Account.getNewsletterlink()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Newsletter link-----")
        Account.clickNewsletter()
        self.logger.info("-----Click On Newsletter Button-----")
        time.sleep(2)

        Newsletter = OpenCartNewsletterPage(driver)

        if Newsletter.isNewsletterNoSelected():
            self.logger.info("Newsletter No option is selected")
            print("Test Passed: Newsletter No option is selected")
            assert True

        else:
            self.logger.info("Newsletter No option is not selected")
            print("Test Failed: Newsletter No option is not selected")
            assert False, "Newsletter No option is not selected"


    def test_005_RegisterUsingExnEmail(self,setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)
        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        register.enterFirstName(CommonFunction.getDataFromExcel(5,2))
        self.logger.info("-----Entered the First Name-----")
        register.enterLastName(CommonFunction.getDataFromExcel(5,3))
        self.logger.info("-----Entered the Last Name-----")
        register.enterEmail(CommonFunction.getDataFromExcel(5,4))
        self.logger.info("-----Entered the Email Address-----")
        register.enterPassword(CommonFunction.getDataFromExcel(5,5))
        self.logger.info("-----Entered the Password-----")
        element = register.getPrivacyPolicy()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Privacy Policy-----")
        register.clickOnPrivacyPolicy()
        self.logger.info("-----Click On Privacy Policy Button-----")
        element = register.getContinueButton()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Continue Button-----")
        register.clickOnCtn()
        self.logger.info("-----Click On Register Button-----")
        actErrorMsgForInvalidEmail = register.getErroMsgInvalidEmail()

        expErrorMsgForInvalidEmail = CommonFunction.getDataFromExcel(5,6)

        if actErrorMsgForInvalidEmail == expErrorMsgForInvalidEmail:

            self.logger.info("Invalid Email Error Message Matched")
            print("Test Case Passed")
            assert True

        else:
            self.logger.info("Invalid Email Error Message Not Matched")
            print("Actual Message:", actErrorMsgForInvalidEmail)
            print("Expected Message:", expErrorMsgForInvalidEmail)
            assert False

    def test_006_RegisterPrivacyPolicyDefault(self, setup):
        driver = setup

        home = OpenCartHomePage(driver)
        home.ClickOnMyAccount()
        self.logger.info("-----Click On MyAccount-----")
        time.sleep(2)
        home.ClickOnRegister()
        self.logger.info("-----Click Register Button-----")
        time.sleep(2)

        register = OpenCartRegisterPage(driver)
        register = OpenCartRegisterPage(driver)
        register.enterFirstName(CommonFunction.getDataFromExcel(6,2))
        self.logger.info("-----Entered the First Name-----")
        register.enterLastName(CommonFunction.getDataFromExcel(6,3))
        self.logger.info("-----Entered the Last Name-----")
        register.enterEmail(CommonFunction.getDataFromExcel(6,4))
        self.logger.info("-----Entered the Email Address-----")
        register.enterPassword(CommonFunction.getDataFromExcel(6,5))
        self.logger.info("-----Entered the Password-----")
        element=register.getPrivacyPolicy()
        CommonFunction.scrollToElement(driver, element)
        self.logger.info("-----Scroll To Privacy Policy-----")

        if register.isPrivacyPolicySelected():
            self.logger.info("Privacy Policy option is Not selected by default.")
            print("Test Passed: Privacy Policy option is Not selected by default.")
            assert True

        else:
             self.logger.info("Privacy Policy option is selected by default")
             print("Test Failed: Privacy Policy option is selected by default.")
             assert False







        






