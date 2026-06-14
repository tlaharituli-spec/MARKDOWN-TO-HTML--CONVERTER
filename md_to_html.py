import markdown

def convert_md_to_html(md_text):
    html = markdown.markdown(md_text)
    return html

def save_html(html_content, filename="output.html"):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(html_content)
    print("HTML file created successfully!")

# ---------------- MAIN ----------------
print("Enter Markdown text (type 'END' to finish):\n")

lines = []
while True:
    line = input()
    if line == "END":
        break
    lines.append(line)

md_text = "\n".join(lines)

html_output = convert_md_to_html(md_text)
save_html(html_output)