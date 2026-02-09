##--------------Initializing Chrome browser-------------------##

# from selenium import webdriver
# c_driver=webdriver.Chrome()

##------------chrome will close automatically hence we should use

# from selenium import webdriver
# chr_opts = webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# chr_driver = webdriver.Chrome(chr_opts)

# from selenium import webdriver
#
# import time
# chr_opts=webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver = webdriver.Chrome(chr_opts)
# c_driver.maximize_window()
#
# c_driver.get("https://www.facebook.com")
#
# time.sleep(5)
#
# c_driver.back()
# time.sleep(5)
#
# c_driver.forward()
# time.sleep(5)
#
# c_driver.refresh()
# time.sleep(5)
#
# c_driver.close()

from selenium import webdriver
import time

from selenium.webdriver.common.by import By

chr_opts=webdriver.ChromeOptions()
chr_opts.add_experimental_option("detach", True)

c_driver = webdriver.Chrome(chr_opts)
c_driver.maximize_window()

c_driver.get("https://www.twitter.com")

c_driver.find_element(By.Id)

print(c_driver.title)

print(c_driver.current_url)

print(c_driver.name)


##------------screenshot------------------##
# c_driver.save_screenshot(r'C:\Users\PRAVEEN KUMAR\PycharmProjects\selenium_training\screenshot\Praveen.png')
# time.sleep(5)

c_driver.close()




















##--------------Initializing Edge browser-------------------##

# import time
#
# from selenium import webdriver
# c_driver=webdriver.Edge()
#
# time.sleep(10)

##----------------------since edge will close automatically we should use edgeoptions-------------------------------------##
#Using edgeoptions

# from selenium import webdriver
# edg_opts=webdriver.EdgeOptions()
#
# edg_opts.add_experimental_option("detach", True)
# edg_driver=webdriver.Edge(edg_opts)

##----------------------------------------------------------##

'''Initializing Firefox browser'''
# import time
#
# from selenium import webdriver
# c_driver=webdriver.Firefox()
#
# time.sleep(10)