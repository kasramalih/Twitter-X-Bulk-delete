# X/Twitter Bulk Deletion Automation

## Overview
This script provides an automated method to mass-delete X (formerly Twitter) posts utilizing Playwright. It circumvents the volume restrictions and API paywalls associated with commercial deletion tools by executing DOM interactions through native browser automation.

## Prerequisites
*   **Browser:** Google Chrome installed locally. The script targets the default application path: `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. The path is based on MacOS addresses, change it based on your OS.
*   **Environment:** Python 3.8+
*   **Data:** A downloaded copy of your official X Data Archive.

## Setup Instructions

1.  **Dependency Installation**
    Execute the following commands to install Playwright and the required browser binaries:
    ```bash
    pip install playwright
    playwright install chromium
    ```

2.  **Archive Formatting**
    *   Request your data archive via X (`Settings > Your account > Download an archive of your data`).
    *   Extract the archive and locate `tweets.js` within the `data` directory.
    *   Open the file in a text editor. Delete the JavaScript variable assignment at the beginning of the file (`window.YTD.tweets.part0 = `) to ensure the file begins with `[` and ends with `]`.
    *   Save the modified file as `tweets.json` in the same directory as the execution script.

## Execution Protocol

The script utilizes a persistent browser context to retain authentication states across sessions, eliminating the need to hardcode credentials.

### Initial Run (Authentication Phase)
Ensure the `headless` parameter is set to `False`. Execute the script:
```bash
python wiper.py
```
A standard Chrome window will initialize. Manually authenticate into your X account. Once the login is successful, return to your terminal interface and press `Enter`. The deletion loop will commence, and your session tokens will be cached in the local `./x_session` directory.

### Continuous/Background Operation
After the initial authentication, you may modify the script to operate invisibly. Change the configuration to `headless=True`. Subsequent executions will reference the `./x_session` directory to bypass the login phase.

## Technical Specifications & Limitations
*   **Browser Fingerprinting:** The script bypasses standard bot detection by utilizing the local Chrome executable rather than the default Playwright test binary, alongside explicit automation-evasion flags (`--disable-blink-features=AutomationControlled`).
*   **Rate Limiting:** Delays are mathematically randomized (`time.sleep(random.uniform(4.5, 9.2))`) to emulate human behavior. Attempting to bypass these delays to accelerate deletion will result in HTTP 429 (Too Many Requests) errors and probable account suspension. 
*   **Strict Element Targeting:** The script isolates the DOM locator to the specific `<article>` node matching the target Tweet ID. This prevents execution failures caused by Playwright interacting with replies or unrelated dropdown menus within the thread hierarchy.

p.s. the current approach is not optimized, I mean the time, I was able to delete 6k of tweets in 18 hours, and it doesnt need to be since we dont want Twitter to get suspicous.