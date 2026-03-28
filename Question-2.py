""" Question-2
Assessment_3_Q2
Description

## Practical Exercise 2 

### Title  
**Automate Myntra Product Selection**

### Description  
Open the Myntra website using Selenium WebDriver (https://www.myntra.com/).  

Automate the process of navigating categories, selecting a product, applying filters, sorting products and adding to bag.

Perform the following steps:  
- Launch the browser and open the Myntra website  
- Maximize the browser window   
- Hover over the **Genz** category 
- Click on **"Jackets Under ₹899"**  
- Select any 2 filter under the product filters (e.g., brand, size, or color)  
- Click on the **Sort By** 'Popularity' 
- Click on the any one product 
- Select size (if mentioned)
- Add to bag
Use appropriate locator strategies such as **XPath / CSS Selectors** and implement **ActionChains** for hovering and clicking.

Students should ensure that:  
- The website opens successfully  
- The hover over the **Genz** category works correctly  
- The correct subcategory is clicked  
- Filters and sorting are applied successfully  
- The specific product is selected and added to bag without errors  

### Expected Outcome  
- The browser launches and opens Myntra website  
- Hovering over **Genz** displays the subcategory  
- **Jackets Under ₹899** is clicked successfully  
- 2 filter checkbox is selected  
- Products are sorted according to the chosen option  
- The specified product is clicked and displayed  
- The product is added to bag
- Script executes smoothly without errors  """


from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.get("https://www.myntra.com/")
driver.maximize_window()
driver.implicitly_wait(5)
# hover over the Genz category
actions=ActionChains(driver)
actions.move_to_element(driver.find_element(By.XPATH,"//a[text()='Genz']")).perform()
sleep(2)
# click on "Jackets Under ₹899"
wait=WebDriverWait(driver,10)
jackets_under_899=wait.until(EC.element_to_be_clickable((By.XPATH,"//a[text()='Jackets Under ₹899']")))
jackets_under_899.click()
# Select any 2 filter under the product filters (e.g., brand, size, or color)  
# selecting Brand Filter
driver.find_element(By.XPATH,"(//label[@class='vertical-filters-label common-customCheckbox'])[2]").click()
sleep(2)
# Selecting color filter
driver.find_element(By.XPATH,"(//label[@class='common-customCheckbox'])[4]").click()
sleep(2)
# Click on the Sort By 'Popularity'
# performing mouse hover on sort by and clicking on popularity
actions.move_to_element(driver.find_element(By.XPATH,"//div[@class='horizontal-filters-sortContainer']")).perform()
sleep(2)
# clicking on popularity
driver.find_element(By.XPATH,"(//label[@class='sort-label '])[3]").click()
# Click on the any one product
wait=WebDriverWait(driver,10)
# clicking on the product
product=wait.until(EC.element_to_be_clickable((By.XPATH,"(//div[@class='product-productMetaInfo'])[6]")))
product.click()
# switching to the new window
driver.switch_to.window(driver.window_handles[1])
sleep(2)
# Select size (if mentioned)
driver.find_element(By.XPATH,"//button[@class='size-buttons-size-button size-buttons-size-button-default']").click()
sleep(2)
# Add to bag
driver.find_element(By.XPATH,"//div[text()='ADD TO BAG']").click()
sleep(2)
driver.quit()


