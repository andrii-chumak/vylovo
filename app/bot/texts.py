import html


def get_welcome_text(first_name: str) -> str:
    safe_name = html.escape(first_name)
    return (
        f"👋 <b>Привіт, {safe_name}! Я Vylovo — бот-помічник для пошуку роботи.</b>\n"
        "Я самостійно моніторю Telegram-канали та чати, "
        "щоб надсилати тобі лише потрібні вакансії."
    )
