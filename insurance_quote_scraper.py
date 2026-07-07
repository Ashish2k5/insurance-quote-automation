from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
import time
import csv

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://www.smcinsurance.com")
first_button='//*[@id="IsOpenCar"]/div/div/label[1]/div[2]/p[1]/a'
second_button='//*[@id="searchManufacture"]'
WebDriverWait(driver,5).until(
    EC.presence_of_element_located((By.XPATH, first_button))
    
)
nonumber_box = driver.find_element(By.XPATH, first_button)
nonumber_box.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, second_button))
)
search_box1 = driver.find_element(By.XPATH, second_button)
search_box1.click()
search_box1.send_keys("MARUTI")
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="manufacture"]/li/div'))
)
dropdown = driver.find_element(By.XPATH, '//*[@id="manufacture"]/li/div')
dropdown.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="searchManuVehicle"]'))
)
search_box2 = driver.find_element(By.XPATH, '//*[@id="searchManuVehicle"]')
search_box2.click()
time.sleep(4)
search_box2.send_keys("SWIFT")
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="vehiclemodel"]/div[2]/div/ul/li[1]'))
)
click_swift= driver.find_element(By.XPATH, '//*[@id="vehiclemodel"]/div[2]/div/ul/li[1]')
click_swift.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="vehiclefuel"]/div[2]/div/ul/li[1]'))
)
fuel_type_petrol = driver.find_element(By.XPATH, '//*[@id="vehiclefuel"]/div[2]/div/ul/li[1]')
fuel_type_petrol.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="searchvariant"]'))
)
search_box3 = driver.find_element(By.XPATH, '//*[@id="searchvariant"]')
search_box3.click()
time.sleep(2)
search_box3.send_keys("LXI (1298 cc)")
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="searchulvariant"]/li[1]'))
)
click_variant = driver.find_element(By.XPATH, '//*[@id="searchulvariant"]/li[1]')
click_variant.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="searchrto"]'))
)
search_box4 = driver.find_element(By.XPATH, '//*[@id="searchrto"]')
time.sleep(2)
search_box4.send_keys("Tn06")
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="searchulrto"]/li'))
)
click_rto = driver.find_element(By.XPATH, '//*[@id="searchulrto"]/li')
click_rto.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="registrationdate"]'))
)
search_box5 = driver.find_element(By.XPATH, '//*[@id="registrationdate"]')
search_box5.click()
time.sleep(2)
search_box5.send_keys(Keys.BACKSPACE * 10)
search_box5.send_keys("10012020")
search_box5.send_keys(Keys.ENTER)
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="expirydate"]'))
)
search_box6 = driver.find_element(By.XPATH, '//*[@id="expirydate"]')
search_box6.click()
time.sleep(2)
search_box6.send_keys(Keys.BACKSPACE * 10)
search_box6.send_keys("16062025")
search_box6.send_keys(Keys.ENTER)
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="pastyearyclaimid"]'))
)
claim_past_year = driver.find_element(By.XPATH, '//*[@id="pastyearyclaimid"]')
claim_past_year.click()
time.sleep(2)
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="previousncb"]'))
)
prev_claim_bonus= driver.find_element(By.XPATH, '//*[@id="previousncb"]')
time.sleep(2)
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="previousncb"]/option[3]'))
)
option_3= driver.find_element(By.XPATH, '//*[@id="previousncb"]/option[3]')
option_3.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="mobile"]'))
)
mob_input=driver.find_element(By.XPATH, '//*[@id="mobile"]')
time.sleep(2)
mob_input.send_keys("9876543210")
time.sleep(2)
mob_input.send_keys(Keys.ENTER)
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="myNumberpop"]/div/div[2]/div[9]/label/button'))
)
submit_button = driver.find_element(By.XPATH, '//*[@id="myNumberpop"]/div/div[2]/div[9]/label/button')
submit_button.click()
WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="100"]/div/div[2]/div[3]/div/a/button'))
)
get_quote_button = driver.find_element(By.XPATH, '//*[@id="100"]/div/div[2]/div[3]/div/a/button')
time.sleep(8)
get_quote_button.click()
time.sleep(10)

mappings ={
    "Image": "/html/body/div[1]/div/div[2]/div/div/div/div[2]/div/div[1]/img",
    "Cover IDV": "//*[@id='root']/div/div[2]/div/div/div/div[2]/div/div[2]/p[1]/span/b",
    "Premium": "//*[@id='netPremium']",
    "+ GST (18%)": "//*[@id='serviceTax']",
    "Total Premium": "//*[@id='TotalPremium']",
    "Discount": "N/A",
    "NCB Discount": "//*[@id='root']/div/div[2]/div/div/div/div[2]/div/div[3]/ul/li/span[2]",
    "Company Name": "//*[@id='root']/div/div[2]/div/div/div/div[3]/div[1]/div[1]/span[1]/b",
    "Variant Of your Car": "//*[@id='root']/div/div[2]/div/div/div/div[3]/div[1]/div[1]/span[2]",
    "Car Registered": "//*[@id='root']/div/div[2]/div/div/div/div[3]/div[1]/div[1]/span[3]",
    "Manufacture Date": "//*[@id='RegistrationDate']/b",
    "Policy For": "//*[@id='PolicyStartDateProposal']/b",
    "Registration Date": "/html/body/div[1]/div/div[2]/div/div/div/div[3]/div[1]/div[2]/p[3]/span/b",
    "Policy Type": "//*[@id='policyType']/b",
    "New Policy Start Date": "/html/body/div[1]/div/div[2]/div/div/div/div[3]/div[1]/div[2]/p[5]/span/b",
    "Current NCB": "//*[@id='currentNCB']/b",
    "New Policy Expiry Date": "/html/body/div[1]/div/div[2]/div/div/div/div[3]/div[1]/div[2]/p[7]/span/b",
    "Previous Year Policy Expiry Date": "/html/body/div[1]/div/div[2]/div/div/div/div[3]/div[1]/div[2]/p[8]/span/b"
}
def extract_and_save_data(wait):
    data = {}
    for field, xpath in mappings.items():
        if xpath == "N/A":
            data[field] = "N/A"
        else:
            try:
                element = wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
                if field == "Image":
                    data[field] = element.get_attribute("src")
                else:
                    data[field] = element.text.strip()
            except Exception as e:
                data[field] = "Not Found"
                print(f"Warning: Could not extract '{field}' -> {e}")

    filename = "smcinsurance_quote_data_.csv"
    with open(filename, mode='w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        writer.writeheader()
        writer.writerow(data)
    print(f"Saved plan data to: {filename}")
    driver.quit()

extract_and_save_data(WebDriverWait(driver, 30))







