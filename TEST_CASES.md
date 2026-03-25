# TEST_CASES.md

> All test cases are written in plain English in Given/When/Then format so that any stakeholder can read and understand them without technical knowledge.

---

## Feature: Product Fulfillment for Client Orders on Power.no

---

## Section 1: General Website Access

---

### TC-01 – Website is Accessible

- **Given** I have the website address for Power.no
- **When** I open the website in a browser
- **Then** the website should load successfully without any errors or blank pages

---

### TC-02 – Search Functionality is Available

- **Given** I am on the Power.no homepage
- **When** the page finishes loading
- **Then** I should see a working search bar that I can type into

---

## Section 2: Client 1 – Samsung Galaxy S26 Ultra 1 TB, Cobalt Violet

---

### TC-03 – Search for Samsung Galaxy S26 Ultra

- **Given** I am on the Power.no homepage
- **When** I type "Samsung Galaxy S26 Ultra" into the search bar and press Enter
- **Then** I should see a list of search results that includes the Samsung Galaxy S26 Ultra

---

### TC-04 – Correct Product Name is Displayed

- **Given** I have searched for "Samsung Galaxy S26 Ultra" on Power.no
- **When** I view the search results
- **Then** I should see a product with the name "Samsung Galaxy S26 Ultra" clearly displayed

---

### TC-05 – Storage Variant 1 TB is Available for Selection

- **Given** I am on the Samsung Galaxy S26 Ultra product page
- **When** I look at the available storage options
- **Then** I should see "1 TB" listed as a selectable storage variant

---

### TC-06 – Select 1 TB Storage for Client 1

- **Given** I am on the Samsung Galaxy S26 Ultra product page and I can see the storage options
- **When** I select the "1 TB" storage option
- **Then** the product page should update to show the 1 TB variant selected

---

### TC-07 – Color Variant Cobalt Violet is Available

- **Given** I am on the Samsung Galaxy S26 Ultra product page with 1 TB selected
- **When** I look at the available color options
- **Then** I should see "Cobalt Violet" listed as a selectable color

---

### TC-08 – Select Cobalt Violet Color for Client 1

- **Given** I am on the Samsung Galaxy S26 Ultra product page with 1 TB storage selected
- **When** I select the "Cobalt Violet" color option
- **Then** the product page should update to confirm the Cobalt Violet color is selected

---

### TC-09 – Product Details Match Client 1's Order

- **Given** I have selected the Samsung Galaxy S26 Ultra with 1 TB storage in Cobalt Violet
- **When** I review the product details shown on the page
- **Then** the product name, storage size, and color should exactly match: "Samsung Galaxy S26 Ultra, 1 TB, Cobalt Violet"

---

### TC-10 – Product is In Stock for Client 1

- **Given** I am on the Samsung Galaxy S26 Ultra 1 TB, Cobalt Violet product page
- **When** I check the availability status
- **Then** the product should show as "In Stock" or available for purchase

---

### TC-11 – Add Samsung Galaxy S26 Ultra to Cart for Client 1

- **Given** the Samsung Galaxy S26 Ultra 1 TB in Cobalt Violet is in stock and selected
- **When** I click the "Add to Cart" or equivalent button
- **Then** the product should be added to the cart with a quantity of 1, and I should see a confirmation

---

## Section 3: Client 2 – Samsung Galaxy S26+ 512 GB, Sky Blue

---

### TC-12 – Search for Samsung Galaxy S26+

- **Given** I am on the Power.no homepage
- **When** I type "Samsung Galaxy S26+" into the search bar and press Enter
- **Then** I should see a list of search results that includes the Samsung Galaxy S26+

---

### TC-13 – Correct Product Name is Displayed for Client 2

- **Given** I have searched for "Samsung Galaxy S26+" on Power.no
- **When** I view the search results
- **Then** I should see a product clearly identified as "Samsung Galaxy S26+", distinct from the S26 Ultra

---

### TC-14 – Storage Variant 512 GB is Available for Selection

- **Given** I am on the Samsung Galaxy S26+ product page
- **When** I look at the available storage options
- **Then** I should see "512 GB" listed as a selectable storage variant

---

### TC-15 – Select 512 GB Storage for Client 2

- **Given** I am on the Samsung Galaxy S26+ product page and I can see the storage options
- **When** I select the "512 GB" storage option
- **Then** the product page should update to show the 512 GB variant selected

---

### TC-16 – Color Variant Sky Blue is Available

- **Given** I am on the Samsung Galaxy S26+ product page with 512 GB selected
- **When** I look at the available color options
- **Then** I should see "Sky Blue" listed as a selectable color

---

### TC-17 – Select Sky Blue Color for Client 2

- **Given** I am on the Samsung Galaxy S26+ product page with 512 GB storage selected
- **When** I select the "Sky Blue" color option
- **Then** the product page should update to confirm the Sky Blue color is selected

---

### TC-18 – Product Details Match Client 2's Order

- **Given** I have selected the Samsung Galaxy S26+ with 512 GB storage in Sky Blue
- **When** I review the product details shown on the page
- **Then** the product name, storage size, and color should exactly match: "Samsung Galaxy S26+, 512 GB, Sky Blue"

---

### TC-19 – Product is In Stock for Client 2

- **Given** I am on the Samsung Galaxy S26+ 512 GB, Sky Blue product page
- **When** I check the availability status
- **Then** the product should show as "In Stock" or available for purchase

---

### TC-20 – Add Samsung Galaxy S26+ to Cart for Client 2

- **Given** the Samsung Galaxy S26+ 512 GB in Sky Blue is in stock and selected
- **When** I click the "Add to Cart" or equivalent button
- **Then** the product should be added to the cart with a quantity of 1, and I should see a confirmation

---

## Section 4: Client 3 – Apple iPad 11" (A16) Wi-Fi 128 GB, Blue

---

### TC-21 – Search for Apple iPad 11" A16

- **Given** I am on the Power.no homepage
- **When** I type "Apple iPad 11 A16" into the search bar and press Enter
- **Then** I should see a list of search results that includes the Apple iPad 11" (A16)

---

### TC-22 – Correct Product Name is Displayed for Client 3

- **Given** I have searched for "Apple iPad 11 A16" on Power.no
- **When** I view the search results
- **Then** I should see a product clearly identified as "Apple iPad 11" (A16)"

---

### TC-23 – Connectivity Variant Wi-Fi is Available for Selection

- **Given** I am on the Apple iPad 11" (A16) product page
- **When** I look at the available connectivity options
- **Then** I should see "Wi-Fi" listed as a selectable connectivity option

---

### TC-24 – Select Wi-Fi Connectivity for Client 3

- **Given** I am on the Apple iPad 11" (A16) product page and I can see the connectivity options
- **When** I select the "Wi-Fi" connectivity option
- **Then** the product page should update to reflect the Wi-Fi variant

---

### TC-25 – Storage Variant 128 GB is Available for Selection

- **Given** I am on the Apple iPad 11" (A16) product page with Wi-Fi selected
- **When** I look at the available storage options
- **Then** I should see "128 GB" listed as a selectable storage variant

---

### TC-26 – Select 128 GB Storage for Client 3

- **Given** I am on the Apple iPad 11" (A16) Wi-Fi product page
- **When** I select the "128 GB" storage option
- **Then** the product page should update to show the 128 GB variant selected

---

### TC-27 – Color Variant Blue is Available

- **Given** I am on the Apple iPad 11" (A16) Wi-Fi product page with 128 GB selected
- **When** I look at the available color options
- **Then** I should see "Blue" listed as a selectable color

---

### TC-28 – Select Blue Color for Client 3

- **Given** I am on the Apple iPad 11" (A16) Wi-Fi 128 GB product page
- **When** I select the "Blue" color option
- **Then** the product page should update to confirm the Blue color is selected

---

### TC-29 – Product Details Match Client 3's Order

- **Given** I have selected the Apple iPad 11" (A16) with Wi-Fi, 128 GB storage, in Blue
- **When** I review the product details shown on the page
- **Then** the product name, model, connectivity, storage, and color should exactly match: "Apple iPad 11" (A16), Wi-Fi, 128 GB, Blue"

---

### TC-30 – Product is In Stock for Client 3

- **Given** I am on the Apple iPad 11" (A16) Wi-Fi 128 GB, Blue product page
- **When** I check the availability status
- **Then** the product should show as "In Stock" or available for purchase

---

### TC-31 – Add Apple iPad to Cart for Client 3

- **Given** the Apple iPad 11" (A16) Wi-Fi 128 GB in Blue is in stock and selected
- **When** I click the "Add to Cart" or equivalent button
- **Then** the product should be added to the cart with a quantity of 1, and I should see a confirmation

---

## Section 5: Out-of-Stock Handling

---

### TC-32 – Out-of-Stock Product is Flagged for Client 1

- **Given** I am on the Samsung Galaxy S26 Ultra 1 TB, Cobalt Violet product page
- **When** the product is not available or out of stock
- **Then** I should see a clear "Out of Stock" or "Not Available" message, and I should not be able to add it to the cart without being notified

---

### TC-33 – Out-of-Stock Product is Flagged for Client 2

- **Given** I am on the Samsung Galaxy S26+ 512 GB, Sky Blue product page
- **When** the product is not available or out of stock
- **Then** I should see a clear "Out of Stock" or "Not Available" message so I can report back to the client

---

### TC-34 – Out-of-Stock Product is Flagged for Client 3

- **Given** I am on the Apple iPad 11" (A16) Wi-Fi 128 GB, Blue product page
- **When** the product is not available or out of stock
- **Then** I should see a clear "Out of Stock" or "Not Available" message so I can inform the client

---

## Section 6: Cart and Order Verification

---

### TC-35 – Cart Contains Exactly One Item Per Client Order

- **Given** I have added the correct product for a client to the cart
- **When** I view the cart
- **Then** the cart should show exactly 1 unit of that product with the correct name, variant, and color

---

### TC-36 – All Three Client Orders Can Be Added Independently

- **Given** I need to fulfill orders for all three clients
- **When** I add each client's product to the cart one by one
- **Then** each product should appear as a separate line item in the cart without affecting the other orders

---

*Test cases drafted in TEST_CASES.md. Ready for @test-runner.*

---

## Execution Steps (for @test-runner)

**Target URL:** https://www.power.no/

### Client 1
1. Navigate to https://www.power.no/
2. Search for "Samsung Galaxy S26 Ultra"
3. Click the product result for Samsung Galaxy S26 Ultra
4. Select storage: 1 TB
5. Select color: Cobalt Violet
6. Verify product details match
7. Check in-stock status
8. Add to cart

### Client 2
1. Navigate to https://www.power.no/
2. Search for "Samsung Galaxy S26+"
3. Click the product result for Samsung Galaxy S26+
4. Select storage: 512 GB
5. Select color: Sky Blue
6. Verify product details match
7. Check in-stock status
8. Add to cart

### Client 3
1. Navigate to https://www.power.no/
2. Search for "Apple iPad 11 A16"
3. Click the product result for Apple iPad 11" (A16)
4. Select connectivity: Wi-Fi
5. Select storage: 128 GB
6. Select color: Blue
7. Verify product details match
8. Check in-stock status
9. Add to cart
