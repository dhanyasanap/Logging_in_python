import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("This is debug message")
logging.info("This is info message")
logging.warning("This is warning message")
logging.error("This is error message")
logging.critical("This is critical message")

#------------------------------------------------

logging.basicConfig(
    filename="data_science.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Project started")
logging.warning("some values are missing")
logging.error("Something went wrong")