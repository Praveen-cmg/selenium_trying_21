import time

from selenium import webdriver

chr_opts = webdriver.ChromeOptions()
chr_opts.add_experimental_option("detach", True)

c_driver = webdriver.Chrome(chr_opts)

c_driver.maximize_window()

c_driver.get("https://testautomationpractice.blogspot.com/")

c_driver.find_element("id","name").send_keys("nanu")
time.sleep(2)

c_driver.find_element("id","email").send_keys("ram@455")
time.sleep(2)
c_driver.find_element("id","phone").send_keys("987456321")
time.sleep(2)
c_driver.find_element("id","textarea").send_keys("i love u so much chaanu")
time.sleep(2)
c_driver.find_element("id","female").click()
time.sleep(2)
c_driver.find_element("id","email").send_keys("")
time.sleep(2)

c_driver.close()

