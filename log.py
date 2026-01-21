import logging
import sys


def init():
    logging.basicConfig(
        level=logging.DEBUG,
        filename="app.log",
        style="{",
        format="{asctime}:{name}:{levelname}:{message}:{process}:{lineno}",
        datefmt="%d-%b-%y %H:%M:%S",
    )
    logging.error("Error occurred")
    logging.info("Error info")


# init()


# get logger object
def loggerObj():
    logging.basicConfig(
        filename="app.log",
        style="{",
        format="{asctime}:{name}:{levelname}:{message}:{process}:{lineno}",
        datefmt="%d-%b-%y %H:%M:%S",
    )
    logger = logging.getLogger(sys.argv[0])
    logger.setLevel(10)
    logger.info("Eroor occured in nowhere")


logging.basicConfig(
    level=logging.DEBUG,
    filename="app.log",
    style="{",
    format="{asctime}:{name}:{levelname}:{message}:{process}:{lineno}",
    datefmt="%d-%b-%y %H:%M:%S",
)

try:
    age = int(input("enter your age: "))

except Exception as obj:
   # logging.error(exc_info = True)
    logging.exception("Exception Details")
