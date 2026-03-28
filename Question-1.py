""" Question-1
Assessement_3_Q1
Description
## Practical Exercise 1 

### Title  
**Automate Product Selection and Delivery Check on ShoppersStack**

### Description  
Open the ShoppersStack website using Selenium WebDriver (https://www.shoppersstack.com/).  

Automate the process of selecting a product category and verifying delivery availability using a pincode.

Perform the following steps:
- Launch the browser and open the ShoppersStack website  
- Maximize the browser window   
- Click on the **"APPLE"** product category  
- Locate the delivery input field and enter the pincode 
- Click on the **"Check"** button  

Use appropriate locator strategies such as **XPath / ID / CSS Selectors** for identifying elements.  
Implement synchronization using both **Implicit Wait** and **Explicit Wait**.

Students should ensure that:
- The website loads successfully  
- The **APPLE** category is clicked correctly  
- The pincode is entered in the delivery field  
- Explicit wait is properly implemented   
- The script runs without timing issues or exceptions  
- Proper locator strategies are used  

### Expected Outcome  
- The browser launches and opens the ShoppersStack website  
- The **APPLE** category page is displayed  
- The pincode  is entered successfully  
- The **Check** button is clicked after becoming clickable  
- Delivery check process is triggered  
- Script executes smoothly without errors  """

from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.get("https://www.shoppersstack.com/")
driver.maximize_window()
driver.implicitly_wait(25)
# click on the "APPLE" product category button
driver.find_element(By.XPATH, "(//span[text()='APPLE'])[2]").click()
sleep(2)
# entering the pincode in the delivery field and clicking on the check button
driver.find_element(By.XPATH, "//input[@name='Check Delivery']").send_keys("302015")
# wait untill the check button becomes clickable and then click on it
wait=WebDriverWait(driver,15)
# clicking on the check button after it becomes clickable
check_button=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@id='Check']")))
# clicking on the check button after it becomes clickable
check_button.click()
sleep(5)
driver.quit()



