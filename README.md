# Google Maps Lead Scraper 📍 - Python Apify Actor

A professional-grade, cloud-deployable **Apify Actor** built in Python using **Playwright**. It crawls Google Maps dynamically, extracts search listings (business names, portal links), navigates to detail pages, and uses regex-based extraction to harvest contact details (phone numbers and country formats) in real-time.

This project is structured as a cloud-native microservice, fully Dockerized and integrated with the **Apify SDK for Python**.

---

## 🚀 Key Features

* **Apify Actor Ready:** Seamlessly runs locally or can be deployed to the Apify Platform with single-command uploads.
* **Input Schema Configured:** Allows customized search queries (e.g., `"dentist in London"`, `"real estate in New York"`) instead of static script configurations.
* **Playwright Asynchronous Scraping:** Employs Playwright's async API to scrape Google Maps dynamically, avoiding rendering drops.
* **Dockerized Execution:** Standardized via a `Dockerfile` using the official Apify Playwright image to ensure error-free browser runs.
* **Smart Phone Extractor:** Seamlessly captures phone details and UAE mobile formats using regex algorithms.

---

## ⚙️ Data Collection Workflow

1. **Get Actor Input:** Reads search query from `Actor.get_input()`.
2. **Launch Browser:** Playwright initializes Chromium in headless mode.
3. **Search Google Maps:** Accesses standard map portals, fills inputs, and presses Enter.
4. **Collect Cards:** Iterates over visual search result tags (`.Nv2PK`).
5. **Deep Dive Detail Pages:** Opens individual business profile pages dynamically to scrape matching contact data.
6. **Normalize Data:** Cleans, compiles, and streams results.

---

## 📁 Repository Structure

```text
Apify-Actor-Python/
│
├── main.py               # Actor logic (Playwright + Apify SDK)
├── actor.json            # Apify Actor schema configuration
├── Dockerfile            # Multi-stage Docker config for cloud runs
├── requirements.txt      # Project libraries (Apify SDK + Playwright)
├── .gitignore            # Git exclusion configuration
└── LICENSE               # MIT License
```

---

## 🛠️ Local Development Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/BnEhab2/Apify-Actor-Python.git
   cd Apify-Actor-Python
   ```

2. **Set up a Virtual Environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Run Locally:**
   ```bash
   python main.py
   ```

---

## ☁️ Deploy to Apify Cloud

You can immediately upload and run this on your Apify account:

1. **Install Apify CLI:**
   ```bash
   npm install -g apify-cli
   ```

2. **Login to your Apify Account:**
   ```bash
   apify login
   ```

3. **Push the Actor:**
   ```bash
   apify push
   ```

---

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.
