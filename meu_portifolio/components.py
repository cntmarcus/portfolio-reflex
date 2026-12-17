import reflex as rx
def nav_link(text: str, icon: str, url: str) -> rx.Component:
    return rx.link(
        rx.hstack(
            rx.text(icon, size="2"),
            rx.text(text, font_weight="medium", size="2"),
            padding_x="16px",
            padding_y="9px",
            border_radius="8px",
            background="#0c0c10",
            border="1px solid rgba(255, 51, 51, 0.25)",
            _hover={
                "border_color": "#ff3333",
                "background": "#160c0e",
                "box_shadow": "0 0 14px rgba(255, 51, 51, 0.22)",
                "transform": "translateY(-1px)",
            },
            transition="all 0.2s ease",
            align="center",
            spacing="2",
        ),
        href=url,
        is_external=not url.startswith("mailto:"),
        color="white",
        text_decoration="none",
    )


def project_card(
    category: str,
    title: str,
    description: str,
    techs: list[str],
    url: str,
) -> rx.Component:
    return rx.link(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.text(
                        category.upper(),
                        color="#ff4d4d",
                        size="1",
                        font_weight="bold",
                        letter_spacing="0.08em",
                    ),
                    rx.spacer(),
                    rx.box(
                        rx.text("GitHub ↗", color="#a1a1aa", size="1", font_weight="medium"),
                        padding_x="8px",
                        padding_y="2px",
                        border_radius="6px",
                        background="rgba(255, 255, 255, 0.04)",
                    ),
                    width="100%",
                    align="center",
                ),
                rx.heading(title, size="5", color="white", letter_spacing="-0.01em"),
                rx.text(
                    description,
                    color="#a1a1aa",
                    size="2",
                    line_height="1.6",
                ),
                rx.spacer(),
                rx.flex(
                    *[
                        rx.box(
                            rx.text(t, color="#fca5a5", size="1", font_weight="medium"),
                            padding_x="9px",
                            padding_y="3px",
                            border_radius="6px",
                            background="rgba(255, 51, 51, 0.09)",
                            border="1px solid rgba(255, 51, 51, 0.22)",
                        )
                        for t in techs
                    ],
                    wrap="wrap",
                    gap="6px",
                    margin_top="8px",
                ),
                align="start",
                spacing="3",
                height="100%",
            ),
            padding="24px",
            border_radius="14px",
            background="#0c0c10",
            border="1px solid rgba(255, 51, 51, 0.25)",
            box_shadow="0 6px 24px rgba(0, 0, 0, 0.65)",
            width="100%",
            height="100%",
            _hover={
                "border_color": "#ff3333",
                "background": "#120b0d",
                "box_shadow": "0 8px 28px rgba(255, 51, 51, 0.18)",
                "transform": "translateY(-4px)",
            },
            transition="all 0.22s ease",
        ),
        href=url,
        is_external=True,
        width="100%",
        height="100%",
        text_decoration="none",
    )

def stack_group(group_title: str, items: list[str]) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                group_title.upper(),
                color="#71717a",
                size="1",
                font_weight="bold",
                letter_spacing="0.08em",
            ),
            rx.flex(
                *[
                    rx.box(
                        rx.text(item, color="#f4f4f5", size="2", font_weight="medium"),
                        padding_x="12px",
                        padding_y="5px",
                        border_radius="7px",
                        background="#121218",
                        border="1px solid rgba(255, 51, 51, 0.22)",
                        _hover={"border_color": "#ff3333"},
                        transition="all 0.2s ease",
                    )
                    for item in items
                ],
                wrap="wrap",
                gap="8px",
            ),
            align="start",
            spacing="2",
        ),
        padding="18px",
        border_radius="12px",
        background="#0c0c10",
        border="1px solid rgba(255, 255, 255, 0.06)",
        width="100%",
    )

def tech_stack_section() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.heading("Stack Técnica", size="6", color="white", letter_spacing="-0.01em"),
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
                    stack_group("Linguagens & Frameworks", ["Python", "Go (Golang)", "FastAPI", "SQL"]),
                    stack_group("Banco de Dados", ["PostgreSQL", "SQLite", "DBeaver"]),
                    stack_group("Ferramentas & Ambiente", ["Docker", "AWS", "Linux", "Git / GitHub"]),
                    columns=rx.breakpoints(initial="1", md="3"),
                    spacing="4",
                    width="100%",
                ),
        
        width="100%",
        margin_top="32px",
        align="start",
    )   
