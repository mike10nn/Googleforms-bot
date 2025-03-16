import random
import threading
import math
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

# Global variables
count = 106
ml = False
tf = False
val = 1
chrome_options = ChromeOptions()
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--incognito")
chrome_options.add_argument("--disable-infobars")
# chrome_options.add_argument("--headless")  # Uncomment for headless mode
# chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--start-maximized")

# Form configuration
total = 150
percents = [
    (70, 20, 5, 3, 2),  # Question 1
    (80, 20),  # Question 2
    (50, 30, 10, 5, 5),  # Question 3
    (20, 80),  # Question 4
    (40, 30, 10, 5, 15),  # Question 5
    (90, 10),  # Question 6
    (5, 10, 10, 30, 45),  # Question 7
    (40, 30, 20, 10)  # Question 8
]
persons = {}
response = 100  # Number of respondents
link = 'https://docs.google.com/forms/d/e/1FAIpQLSeNLR3WkjVHsESfZpkHqmPHceu2FeLRcMEEAln-gIa_Pv-cjA/viewform?usp=dialog'  # Form link

# Initialize respondents' data
for n in range(total):
    persons[f"{n + 1}"] = []

mno = 1
for question in percents:
    for option in question:
        rispondant = math.floor(option * 1.5)
        for ko in range(rispondant):
            persons[f"{mno}"].append(question.index(option))
            mno += 1
    mno = 1

# Function to fill the form
def fillForm(link_):
    global tf, count, val, ml
    try:
        print("Starting the Chrome WebDriver...")
        driver = webdriver.Chrome(service=Service("./chromedriver.exe"), options=chrome_options)
        if not ml:
            val = 1
        for m in range(val):
            temp = count
            count += 1
            print(f"Filling form for respondent {temp}...")
            driver.get(link_)
            time.sleep(2)  # Wait for the page to load

            # Answer questions
            questions = driver.find_elements(By.CSS_SELECTOR, '.geS5n')
            for i, question_ in enumerate(questions):
                try:
                    print(f"Processing question {i + 1}...")
                    # Find all options in the question
                    choices = question_.find_elements(By.CSS_SELECTOR, '.docssharedWizToggleLabeledContainer.ajBQVb')
                    if not choices:
                        print(f"No choices found for question {i + 1}. Skipping...")
                        continue

                    # Select the appropriate choice based on the pre-defined data
                    num = persons[f"{temp}"][i]
                    print(f"Question {i + 1}: Selecting choice {num + 1}")
                    choices[num].click()
                except Exception as e:
                    print(f"Error processing question {i + 1}: {e}")

            # Submit the form
            try:
                submit_button = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, 'div[role="button"][aria-label="Submit"]'))
                )
                submit_button.click()
                print("Form submitted.")
            except Exception as e:
                print(f"Error submitting form: {e}")

            time.sleep(2)  # Wait before starting the next submission
        tf = True
        ml = False
        val = 1
        driver.quit()
    except Exception as e:
        print(f"Error in fillForm: {e}")

# Function to handle multiple runs
def multiRun(key1, key2):
    global tf, ml, val
    tf = False
    if int(key2) > 4:
        ml = True
        val = math.ceil(int(key2) / 4)
        key2 = 4
    for i in range(int(key2)):
        threading.Thread(target=fillForm, args=(key1,)).start()
        time.sleep(3)
    time.sleep(5)

# Main function to start form filling
def formFill(key1, key2):
    try:
        multiRun(key1, key2)
        while True:
            if tf:
                print(f'{key2} times form fill done.')
                break
    except Exception as e:
        print(e)
        print('Error in filling your form. Your form might contain questions other than MCQ or have email verification.')

# Start the form filling process
formFill(link, response)