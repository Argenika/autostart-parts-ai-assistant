"""
Handlers — procesa los mensajes entrantes del bot
"""

from telegram import Update
from telegram.ext import ContextTypes
from ai.interpreter import interpret_query
from database.queries import search_parts, get_compatible_parts


async def handle_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        " Привет! Я помогу найти запчасти КАМАЗ, МАЗ, МАДАРА и Cummins.\n"
        "Опишите нужную деталь — я найду её в каталоге.\n\n"
        "Пример: *нужен фильтр масла для КАМАЗа 740*",
        parse_mode="Markdown"
    )


async def handle_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        " Как использовать:\n"
        "• Опишите деталь своими словами\n"
        "• Укажите модель грузовика если знаете\n"
        "• Можно написать артикул если есть\n\n"
        "Я пойму и найду подходящие варианты!"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(" Ищу...")

    # IA interpreta la consulta del usuario
    interpreted = await interpret_query(user_text)

    if not interpreted:
        await update.message.reply_text(
            " Не понял запрос. Попробуйте уточнить — например: "
            "*фильтр масла КАМАЗ 740* или *тормозные колодки МАЗ 5440*",
            parse_mode="Markdown"
        )
        return

    # Busca en el catálogo
    results = search_parts(
        part_type=interpreted.get("part_type"),
        truck_model=interpreted.get("truck_model"),
        article=interpreted.get("article")
    )

    #  Si no hay stock, busca compatibles
    if not results:
        results = get_compatible_parts(
            part_type=interpreted.get("part_type"),
            truck_model=interpreted.get("truck_model")
        )
        if results:
            await update.message.reply_text("⚠️ Точного совпадения нет. Совместимые варианты:")
        else:
            await update.message.reply_text("😔 По вашему запросу ничего не найдено. Попробуйте уточнить.")
            return

    # Formatea y envía respuesta
    response = format_results(results)
    await update.message.reply_text(response, parse_mode="Markdown")


def format_results(parts: list) -> str:
    lines = []
    for part in parts[:5]:  # máximo 5 resultados
        stock = " В наличии" if part.get("in_stock") else " Нет в наличии"
        lines.append(
            f"*{part['name']}*\n"
            f"Артикул: `{part['article']}`\n"
            f"{stock}\n"
        )
    return "\n".join(lines) or "Ничего не найдено."
