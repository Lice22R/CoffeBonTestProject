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
html = html.replace("</style>", (root / "barista.css").read_text() + "</style>", 1)
start = html.index('<a class="logo"')
end = html.index('</a>', start)
html = html[:start] + '<a class="logo" href="#home">КофеБон' + html[end:]
html = html.replace('id="chat-title">Бон-бариста', 'id="chat-title">За стойкой · Бон-бариста')
html = html.replace('aria-label="Отправить">→', 'aria-label="Отправить">Отправить')
html = html.replace('<button>Меню</button><button>Адреса</button><button>Бон-Пасс</button><button>Корзина</button>',
                    '<button>Покажи меню</button><button>Холодный кофе</button><button>С молоком</button>')
html = html.replace('</main>', '''</main>
<div class="demo-foot">Учебная кофейня · Цены и адреса из проекта. Предзаказ создаётся только в этой демонстрации.</div>''')
html = html.replace('    const inline = route === "home";', '''    const inline = route === "home";
    (inline ? $(".demo-foot") : chat).append($(".chat-demo"));''')
(target / "index.html").write_text(html)
