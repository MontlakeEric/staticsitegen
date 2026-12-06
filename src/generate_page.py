import logging
from pathlib import Path
from md_to_html import markdown_to_html_node
from extract_blocks import extract_title

logger = logging.getLogger(__name__)

def generate_page(from_path, template_path, dest_path):
    # Print a message like "Generating page from from_path to dest_path using template_path".
    logger.info("Generating page from %s to %s using %s", from_path, dest_path, template_path)

    # Read the markdown file at from_path and store the contents in a variable.
    with open(from_path, "r") as f:
        markdown_content = f.read()

    # Read the template file at template_path and store the contents in a variable.
    with open(template_path, "r") as f:
        template_content = f.read()

    # Use your markdown_to_html_node function and .to_html() method to convert the markdown file to an HTML string.
    html_content = markdown_to_html_node(markdown_content).to_html()

    # Use the extract_title function to grab the title of the page.
    title = extract_title(markdown_content)

    # Replace the {{ Title }} and {{ Content }} placeholders in the template with the HTML and title you generated.
    final_html = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_content)

    # Write the new full HTML page to a file at dest_path. Be sure to create any necessary directories if they don't exist.

    # Ensure the destination directory exists
    Path(dest_path).parent.mkdir(parents=True, exist_ok=True)

    # Write the final HTML to the destination file
    with open(dest_path, "w") as f:
        f.write(final_html)
