# import time
# from selenium import webdriver
#
# chr_opt = webdriver.ChromeOptions()
# chr_opt.add_experimental_option("detach", True)
# c_driver = webdriver.Chrome(chr_opt)
#
# c_driver.get("https://www.saucedemo.com/")
# c_driver.maximize_window()
#
# c_driver.find_element("name","user-name").send_keys("idle")
# time.sleep(5)
#
# c_driver.find_element("id","login-button").click()
# time.sleep(5)
#
# c_driver.close()

#contains methods........

# import time
# from operator import contains
#
# from selenium import webdriver
#
# chr_opt = webdriver.ChromeOptions()
# chr_opt.add_experimental_option("detach", True)
# c_driver = webdriver.Chrome(chr_opt)
#
# c_driver.get("https://demowebshop.tricentis.com/")
# c_driver.maximize_window()
#
# c_driver.find_element("xpath",'(//a[contains(text(),"Books")])[3]').click()
#
# time.sleep(2)
#
# c_driver.find_element("xpath",'(//a[contains(text(),"Computers")])[3]').click()

import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://in.tradingview.com/')
driver.maximize_window()
time.sleep(2)

driver.find_element('xpath', '//span[text()="Search"]').click()
time.sleep(2)
driver.find_element('xpath', '//input[@type="search"]').send_keys('MRF')
time.sleep(2)
driver.find_element('xpath', '(//button[@aria-label="Search"])[3]').click()
time.sleep(2)

mrf = driver.find_element('xpath', '(//span[text()="MRF"])[4]/../../..//span[@class="priceWrapper-qWcO4bp9"]')
print(mrf.text)

