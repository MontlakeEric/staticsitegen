import logging
import argparse
from copy_dir import copy_dir
from generate_page import generate_pages_recursive

logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Build the static site.")
    parser.add_argument("-v", "--verbose", action="store_true", help="log each file copied")
    args = parser.parse_args()
    
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )

    copy_dir("./static", "./public")
    generate_pages_recursive("./content", "./template.html", "./public")

if __name__ == "__main__":
	main()

