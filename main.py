import logging

# Setup basic logging
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def main():
    logging.info("App started.")
    print("Hello, this is your new project template.")
    logging.info("App finished.")

if __name__ == "__main__":
    main()
