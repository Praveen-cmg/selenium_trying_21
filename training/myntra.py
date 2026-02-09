'''
1->wap to print the shoe name and shoe price of adidas original shoes in myntra
wap to print the colors available for adidas original shoes in https://www.myntra.com/
wap to print the menu items of the items available in domino's pizza in https://www.zomato.com/bangalore/delivery
wap to fetch all the recommended movies in https://in.bookmyshow.com/
'''

#----------------------1 question-------------------#

# from selenium import webdriver
# import time
#
# chr_opts=webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver=webdriver.Chrome(chr_opts)
# c_driver.maximize_window()
#
# c_driver.get("https://www.myntra.com/")
# time.sleep(2)
#
# c_driver.find_element("xpath",'//input[@class="desktop-searchBar"]').send_keys("Adidas Originals Shoes")
# time.sleep(2)
#
# c_driver.find_element("xpath",'//span[@class="myntraweb-sprite desktop-iconSearch sprites-search"]').click()
# time.sleep(2)
#
# addidas_shoes=c_driver.find_elements("xpath",'//div[@class="search-searchProductsContainer row-base"]//a')
# print(addidas_shoes)
#
# for shoes in addidas_shoes:
#     print(shoes.text)

#-------------------------2 question----------------------#

# from selenium import webdriver
# import time
#
# chr_opts=webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver=webdriver.Chrome(chr_opts)
# c_driver.maximize_window()
#
# c_driver.get("https://www.myntra.com/")
# time.sleep(2)
#
# c_driver.find_element("xpath",'//input[@class="desktop-searchBar"]').send_keys("Adidas Originals Shoes")
# time.sleep(2)
#
# c_driver.find_element("xpath",'//span[@class="myntraweb-sprite desktop-iconSearch sprites-search"]').click()
# time.sleep(2)
#
# c_driver.find_element("xpath",'//div[@class="colour-more"]').click()
#
# colors=c_driver.find_elements("xpath",'(//div[@class="vertical-filters-filters"])[2]//li')
#
# for color in colors:
#     print(color.text)



#----------------------------------3 question---------------------------#
#
# from selenium import webdriver
# import time
#
# chr_opts=webdriver.ChromeOptions()
# chr_opts.add_experimental_option("detach", True)
#
# c_driver=webdriver.Chrome(chr_opts)
# c_driver.maximize_window()
#
# c_driver.get("https://www.zomato.com/bangalore/delivery")
# time.sleep(2)
#
# c_driver.find_element("xpath",'//input[@class="sc-dBfaGr dyyfrm"]').send_keys("Domino's Pizza")
# time.sleep(2)
#
# c_driver.find_element("xpath",'(//i[@class="sc-rbbb40-1 iFnyeo"])[3]').click()
# time.sleep(2)



# num = 231
#
# words = {
#     0: "ZERO",
#     1: "ONE",
#     2: "TWO",
#     3: "THREE",
#     4: "FOUR",
#     5: "FIVE",
#     6: "SIX",
#     7: "SEVEN",
#     8: "EIGHT",
#     9: "NINE"
# }
#
# result = ""
#
# while num > 0:
#     digit = num % 10
#     result = words[digit] + " " + result
#     num = num // 10
#
# print(result[:-1])




from selenium import webdriver
import time

chr_opts=webdriver.ChromeOptions()
chr_opts.add_experimental_option("detach", True)

c_driver=webdriver.Chrome(chr_opts)
c_driver.maximize_window()

c_driver.get("https://www.myntra.com/")










