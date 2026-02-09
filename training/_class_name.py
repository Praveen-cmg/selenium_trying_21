from selenium import webdriver
import time

chr_opts = webdriver.ChromeOptions()
chr_opts.add_experimental_option("detach", True)
c_driver = webdriver.Chrome(chr_opts)

c_driver.get("https://demowebshop.tricentis.com/")
time.sleep(5)
c_driver.maximize_window()

c_driver.find_element("class name","ico-register").click()
time.sleep(5)

c_driver.find_element("class name","ico-login").click()
time.sleep(5)

c_driver.find_element("class name","cart-label").click()
time.sleep(5)

c_driver.close()
time.sleep(5)