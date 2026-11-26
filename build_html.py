from pathlib import Path
import nbformat
from nbconvert import HTMLExporter

BASE_DIR = Path(__file__).resolve().parent
ANALYSIS_DIR = BASE_DIR / 'analysis'
HTML_FILE = BASE_DIR / 'docs' / 'index.html'

# Retrieve notebooks in the correct order
notebooks = sorted(ANALYSIS_DIR.glob('part*.ipynb'))

# Combine all notebooks into a single notebook
combined_notebook = nbformat.v4.new_notebook()

for notebook_path in notebooks:
    notebook = nbformat.read(notebook_path, as_version=4)
    combined_notebook.cells.extend(notebook.cells)

# Convert the combined notebook to HTML without executing its code
exporter = HTMLExporter(template_name='lab')
html, _ = exporter.from_notebook_node(combined_notebook)

# Add an interactive Table of Contents
toc_code = """
<style>

.jp-CodeCell pre {
    white-space: pre-wrap !important;
    overflow-wrap: anywhere;
    word-break: normal;
}

#custom-toc {
    position: fixed;
    top: 20px;
    left: 20px;
    width: 280px;
    max-height: 90vh;
    overflow-y: auto;
    padding: 16px;
    background: white;
    border: 1px solid #ddd;
    border-radius: 8px;
    font-size: 14px;
    z-index: 9999;
    box-sizing: border-box;
}

#custom-toc ul {
    list-style: none;
    padding-left: 0;
}

#custom-toc li {
    margin-bottom: 10px;
}

#custom-toc a {
    text-decoration: none;
    color: #245b91;
}

#custom-toc a:hover {
    text-decoration: underline;
}

#custom-toc .level-2 {
    padding-left: 12px;
}

#custom-toc .level-3 {
    padding-left: 24px;
}

body {
    margin-left: 330px !important;
}

html {
    scroll-behavior: smooth;
}

@media (max-width: 900px) {
    #custom-toc {
        position: static;
        width: auto;
        max-height: none;
        margin: 16px;
    }

    body {
        margin-left: 0 !important;
    }
}

@media print {
    #custom-toc {
        display: none;
    }

    body {
        margin-left: 0 !important;
    }
}
</style>

<script>
document.addEventListener("DOMContentLoaded", function () {
    const toc = document.createElement("nav");
    toc.id = "custom-toc";

    const title = document.createElement("h3");
    title.textContent = "Table of Contents";
    toc.appendChild(title);

    const list = document.createElement("ul");

    document.querySelectorAll("h1, h2, h3").forEach((heading, index) => {
        const headingText = heading.textContent.replace("¶", "").trim();

        if (headingText === "Table of Contents") {
            return;
        }

        heading.id = "section-" + index;

        const item = document.createElement("li");
        item.className = "level-" + heading.tagName.substring(1);

        const link = document.createElement("a");
        link.href = "#" + heading.id;
        link.textContent = headingText;

        item.appendChild(link);
        list.appendChild(item);
    });

    toc.appendChild(list);
    document.body.prepend(toc);
});
</script>
"""

html = html.replace('</body>', toc_code + '\n</body>')
html = html.replace(
    '<title>Notebook</title>',
    '<title>Santander–Erste Strategic Analysis</title>'
)

# Save the final HTML report
HTML_FILE.parent.mkdir(parents=True, exist_ok=True)
HTML_FILE.write_text(html, encoding='utf-8')