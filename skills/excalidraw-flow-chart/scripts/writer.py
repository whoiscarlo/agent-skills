drawing = {
    "type": "excalidraw", "version": 2, "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
    "elements": elements, "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {},
}
text_section = "\n\n".join(f"{entry['text']} ^{entry['id']}" for entry in text_entries)
document = (
    "---\n\nexcalidraw-plugin: parsed\ntags: [excalidraw]\n\n---\n"
    "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n\n"
    "# Excalidraw Data\n\n## Text Elements\n" + text_section + "\n\n%%\n## Drawing\n```json\n"
    + json.dumps(drawing, indent=1, ensure_ascii=False) + "\n```\n%%"
)
with open(sys.argv[1], "w") as output:
    output.write(document)
print(len(elements), "elements")
