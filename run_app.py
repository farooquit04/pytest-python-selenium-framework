#!/usr/bin/env python3
"""
Simple script to run the application directly without pytest.
Opens the browser and keeps it running until user exits.
"""
import os
import time
from dotenv import load_dotenv
from core_driver.driver_factory import WebDriverFactory
from utils.logger import Logger, LogLevel

log = Logger(log_lvl=LogLevel.INFO).get_instance()

def run_application():
    """Run the application by opening the browser to the configured URL."""
    try:
        # Load environment variables
        load_dotenv(dotenv_path=".env")
        
        log.info("=" * 60)
        log.info("Starting Application Runner")
        log.info("=" * 60)
        
        # Create driver
        driver = WebDriverFactory().create_driver(environment="dev", driver_type="local")
        log.info("✓ Browser launched successfully!")
        log.info(f"✓ Current URL: {driver.current_url}")
        log.info("=" * 60)
        
        # Keep the browser open
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            log.info("\nClosing browser...")
            driver.quit()
            log.info("✓ Browser closed successfully!")
            
    except Exception as e:
        log.error(f"Error running application: {e}")
        raise

if __name__ == "__main__":
    run_application()
