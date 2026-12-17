import reflex as rx
import urllib
from .components import nav_link, project_card, tech_stack_section

GITHUB_URL = "https://github.com/cntmarcus"
LINKEDIN_URL = "https://www.linkedin.com/in/marcus-o-dev/"

_HOST = "m" + "a" + "i" + "l" + chr(46) + "g" + "o" + "o" + "g" + "l" + "e" + chr(46) + "c" + "o" + "m"
_DESTINO = (
    "https" + chr(58) + chr(47) + chr(47) + _HOST + "/mail/?view=cm&fs=1"
    "&to=marcusviniciuscanet77" + chr(64) + "gmail.com"
    "&body=Ol%C3%A1%20Marcus%2C%20tudo%20bem%3F%0A%0A" 
)

_ACCOUNTS = "a" + "c" + "c" + "o" + "u" + "n" + "t" + "s" + chr(46) + "g" + "o" + "o" + "g" + "l" + "e" + chr(46) + "c" + "o" + "m"
GMAIL_URL = (
    "https" + chr(58) + chr(47) + chr(47) + _ACCOUNTS + "/ServiceLogin?service=mail&continue="
    + urllib.parse.quote(_DESTINO, safe="")
)



SITEPULSE_URL = GITHUB_URL + "/sitepulse"
DELIVERY_URL = GITHUB_URL + "/Projeto-Delivery---API"
HARDWAREPULSE_URL = GITHUB_URL + "/HardwarePulse"

TYPING_JS = """
(function() {
  const titleText = "Olá, meu nome é Marcus Vinicius";
  const subPhrases = [
    "Desenvolvedor Backend",
    "Estudante de Engenharia de Software",
    "Python | Go | PostgreSQL | Docker",
    "Arquitetura de APIs & Sistemas"
  ];
  let tIdx = 0;
  function typeTitle() {
    const el = document.getElementById("typed-title");
    if (!el) { setTimeout(typeTitle, 200); return; }
    if (tIdx <= titleText.length) {
      el.textContent = titleText.slice(0, tIdx++);
      setTimeout(typeTitle, 70);
    } else {
      setTimeout(() => {
        const subCursor = document.getElementById("cursor-sub");
        if (subCursor) subCursor.style.display = "inline";
        typeSub();
      }, 400);
    }
  }
  let pIdx = 0, cIdx = 0, deleting = false;
  function typeSub() {
    const el = document.getElementById("typed-sub");
    if (!el) return;
    const current = subPhrases[pIdx];
    if (!deleting) {
      el.textContent = current.slice(0, cIdx++);
      if (cIdx > current.length) {
        deleting = true;
        setTimeout(typeSub, 1300);
        return;
      }
    } else {
      el.textContent = current.slice(0, cIdx--);
      if (cIdx < 0) {
        deleting = false;
        cIdx = 0;
        pIdx = (pIdx + 1) % subPhrases.length;
      }
    }
    setTimeout(typeSub, deleting ? 40 : 65);
  }
  typeTitle();
})();
"""

def index() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.vstack(
                rx.avatar(
                    src="/perfil.jpg",
                    fallback="MV",
                    size="8",
                    radius="full",
                    border="2px solid #ff3333",
                    box_shadow="0 0 24px rgba(255, 51, 51, 0.28)",
                ),
                rx.html(
                    """
                    <div style="text-align: center; font-family: 'Fira Code', monospace; margin: 4px 0;">
                      <div style="font-size: 26px; font-weight: 700; color: #ffffff; min-height: 38px;">
                        <span id="typed-title"></span><span id="cursor-title" style="color: #ffffff; animation: blink 0.8s infinite;">|</span>
                      </div>
                      <div style="font-size: 16px; font-weight: 500; color: #ff3333; min-height: 26px; margin-top: 2px;">
                        <span id="typed-sub"></span><span id="cursor-sub" style="display: none; color: #ff3333; animation: blink 0.8s infinite;">|</span>
                      </div>
                    </div>
                    <style>
                      @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
                    </style>
                    """
                ),
                rx.script(TYPING_JS),
                rx.text(
                    "Estudante de Engenharia de Software com foco em desenvolvimento Backend, construindo projetos ligados a APIs, banco de dados e arquitetura de sistemas com Python, Go, FastAPI, PostgreSQL e Docker.",
                    color="#a1a1aa",
                    text_align="center",
                    max_width="640px",
                    line_height="1.6",
                    size="3",
                ),
                rx.flex(
                    nav_link("GitHub", "🐈‍⬛", GITHUB_URL),
                    nav_link("LinkedIn", "💼", LINKEDIN_URL),
                    nav_link("E-mail", "✉️", GMAIL_URL),
                    wrap="wrap",
                    justify="center",
                    gap="12px",
                    margin_top="8px",
                ),
                align="center",
                spacing="4",
                width="100%",
            ),

            rx.vstack(
                rx.hstack(
                    rx.heading("Projetos em Destaque", size="6", color="white", letter_spacing="-0.01em"),
                    rx.box(
                        height="1px",
                        flex="1",
                        background="linear-gradient(90deg, rgba(255,51,51,0.4), transparent)",
                        margin_left="12px",
                    ),
                    width="100%",
                    align="center",
                    margin_bottom="8px",
                ),
                rx.grid(
                    project_card(
                        "Distributed SaaS",
                        "SitePulse",
                        "Plataforma distribuída para monitoramento de uptime e latência em tempo real com workers concorrentes e alertas.",
                        ["Go", "Python", "FastAPI", "PostgreSQL"],
                        SITEPULSE_URL,
                    ),
                    project_card(
                        "Backend & REST",
                        "API Delivery",
                        "Sistema backend para gestão de pedidos, validação de payloads JSON, regras de negócio e roteamento HTTP estruturado.",
                        ["Python", "REST APIs", "JSON", "Clean Code"],
                        DELIVERY_URL,
                    ),
                    project_card(
                        "Data & Automação",
                        "HardwarePulse",
                        "Pipeline automatizado para processamento de dados e geração dinâmica de visualizações gráficas analíticas.",
                        ["Python", "Data Viz", "Automação"],
                        HARDWAREPULSE_URL,
                    ),
                    columns=rx.breakpoints(initial="1", md="2"),
                    spacing="4",
                    width="100%",
                ),
                width="100%",
                spacing="3",
                margin_top="32px",
                align="start",
            ),

            tech_stack_section(),

            rx.hstack(
                rx.text("Marcus Vinicius • Backend Engineering", color="#52525b", size="2"),
                rx.spacer(),
                rx.text("Built with Python & Reflex", color="#52525b", size="2"),
                width="100%",
                padding_top="24px",
                margin_top="24px",
                border_top="1px solid rgba(255, 255, 255, 0.06)",
            ),

            max_width="900px",
            width="100%",
            padding_x="24px",
            padding_y="56px",
            align="center",
            spacing="5",
        ),
        background="#050507",
        min_height="100vh",
        width="100%",
    )

app = rx.App(
    theme=rx.theme(
        appearance="dark",
        accent_color="red",
    ),
)
app.add_page(index, title="Marcus Vinicius | Backend Developer")
