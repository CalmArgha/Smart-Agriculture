from js import fetch, document
import asyncio
import re

def text_to_html(text):
    html = ""

    for line in text.split("\n"):
        line = line.strip()

        if not line:
            continue

        # Bullet with bold title
        if line.startswith("*"):
            # extract **Title:** part
            match = re.match(r"\*\s+\*\*(.+?)\:\*\*\s*(.+)", line)
            if match:
                title = match.group(1)
                content = match.group(2)
                html += f"<p><strong>{title}:</strong> {content}</p>"
            else:
                html += f"<p>{line[1:].strip()}</p>"

        # Normal paragraph
        else:
            html += f"<p>{line}</p>"

    return html


async def load_text():
    response = await fetch("potato.txt")
    text = await response.text()

    html = text_to_html(text)
    document.querySelector("#rice").innerHTML = html


asyncio.ensure_future(load_text())
