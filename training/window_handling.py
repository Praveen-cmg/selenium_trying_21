# from selenium import webdriver
# import time
#
# chr_opts = webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver=webdriver.Chrome(chr_opts)
#
# c_driver.get('https://demowebshop.tricentis.com/')
# c_driver.maximize_window()
# time.sleep(2)
#
# parent_handle = c_driver.current_window_handle
# print(parent_handle)
#
# c_driver.find_element("xpath","//a[text()='YouTube']").click()
# time.sleep(2)
#
# def handle_window():
#     return c_driver.window_handles
#
# for handle in handle_window():
#     c_driver.switch_to.window(handle)
#     if 'youtube' in c_driver.current_url:
#         c_driver.find_element('xpath', '//input[@name="search_query"]').send_keys('selenium classes')
#         time.sleep(2)
#
# c_driver.switch_to.window(parent_handle)
# time.sleep(2)
#
# c_driver.find_element('xpath', '//a[text()="Google+"]').click()
# time.sleep(2)
#
# for handle in handle_window():
#     c_driver.switch_to.window(handle)
#     if 'googleblog' in c_driver.current_url:
#         c_driver.find_element('xpath', '//input[@placeholder="Search blog"]').send_keys('google camera')


#------------------------EX2-----------------------#

# from selenium import webdriver
# from selenium.webdriver import Keys
# from selenium.webdriver.common.action_chains import ActionChains
# import time
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# ac = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
# driver.maximize_window()
# time.sleep(2)
#
# parent_handle = driver.current_window_handle
#
# # (//a[text()="Home"])[1]
#
# home=driver.find_element("xpath",'(//a[text()="Home"])[1]').click()
# ac.move_to_element(home).perform()
# time.sleep(2)