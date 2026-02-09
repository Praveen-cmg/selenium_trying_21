# from selenium import webdriver
# import time
#
# chr_opts=webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver=webdriver.Chrome(chr_opts)
#
# c_driver.get("https://www.myntra.com/")
# c_driver.maximize_window()
#
# # time.sleep(2)
# #
# # links=c_driver.find_elements("xpath",'//div[@class="desktop-pSearchlinks"]//a')
# #
# # time.sleep(1)
# #
# # for link in links:
# #     print(link.text)
#
#
# c_driver.find_element("xpath",'//input[@class="desktop-searchBar"]').click()
# time.sleep(1)
# c_driver.find_element("xpath",'//input[@class="desktop-searchBar"]').send_keys("Adidas Casual Shoes")
# time.sleep(1)

from selenium import webdriver
import time

chr_opts=webdriver.ChromeOptions()
chr_opts.add_experimental_option("detach", True)

c_driver=webdriver.Chrome(chr_opts)

c_driver.get("https://testautomationpractice.blogspot.com/")
c_driver.maximize_window()
time.sleep(2)

c_driver.find_elements("xpath",'//div[@id="broken-links"]//a').click()
time.sleep(2)



