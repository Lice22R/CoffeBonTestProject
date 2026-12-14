"""Generate the standalone Pages site from the same chat and menu."""
from pathlib import Path

root = Path(__file__).resolve().parent
target = root.parent / "BonBarista"
target.mkdir(exist_ok=True)
html = (root / "index.html").read_text()
html = html.replace("<body>", '<body class="standalone">', 1)
html = html.replace("<title>Кофебон — кофе по пути", "<title>Бон-бариста · Кофебон", 1)
html = html.replace('aria-labelledby="h-home"', 'aria-labelledby="bon-title"', 1)
html = html.replace('<h2 id="bon-title">Бон-бариста</h2>', '<h1 id="bon-title">Бон-бариста</h1>')
html = html.replace(".bon-copy h2", ".bon-copy h1")
(target / "index.html").write_text(html)
