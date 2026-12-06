import logging
import os
from pathlib import Path
from md_to_html import markdown_to_html_node
from extract_blocks import extract_title

logger = logging.getLogger(__name__)

def generate_page(basepath, from_path, template_path, dest_path):
    # Print a message like "Generating page from from_path to dest_path using template_path".
    logger.info("Generating page from %s to %s using %s", from_path, dest_path, template_path)

    # Ensure all 3 are Path objects, converting from strings if necessary, keeping support for both string and Path input
    from_path = Path(from_path)
    template_path = Path(template_path)
    dest_path = Path(dest_path)

    markdown_content = from_path.read_text()
    template_content = template_path.read_text()

    html_content = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)
    final_html = (
        template_content
        .replace("{{ Title }}", title)
        .replace("{{ Content }}", html_content)
        .replace("href=\"/", f"href=\"{basepath}")
        .replace("src=\"/", f"src=\"{basepath}")
    )

    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_text(final_html)

def generate_pages_recursive(basepath, dir_path_content, template_path, dest_dir_path):
	logger.info("Generating pages from %s to %s using %s", dir_path_content, dest_dir_path, template_path)

	content_dir = Path(dir_path_content)
	for from_path in content_dir.rglob("*.md"):
		relative_path = from_path.relative_to(content_dir)
		dest_path = Path(dest_dir_path) / relative_path.with_suffix(".html")
		generate_page(basepath, from_path, template_path, dest_path)