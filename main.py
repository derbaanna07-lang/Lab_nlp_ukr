import gradio as gr
from nlp_logic import get_nouns_from_text, analyze_specific_noun

def interface_process_text(text):
    """Обробка тексту для інтерфейсу."""
    try:
        highlighted, nouns_list = get_nouns_from_text(text)
        
        # Оновлюємо випадаючий список
        new_dropdown = gr.Dropdown(
            choices=nouns_list, 
            value=nouns_list[0] if nouns_list else None, 
            interactive=True
        )
        return highlighted, new_dropdown, ""
    except Exception as e:
        return [], gr.Dropdown(choices=[]), f"⚠️ Помилка: {str(e)}"

def interface_analyze_word(word):
    """Аналіз конкретного слова."""
    try:
        return analyze_specific_noun(word)
    except Exception as e:
        return f"Помилка аналізу: {str(e)}"

# Інтерфейс
with gr.Blocks() as demo:
    
    gr.Markdown("# 🇺🇦 NLP Лабораторна робота")
    gr.Markdown("Варіант 11. Виділення іменників та їх класифікація.")

    with gr.Row():
        with gr.Column(scale=1):
            input_text = gr.Textbox(
                label="Вхідний текст", 
                placeholder="Введіть текст українською мовою...", 
                lines=5
            )
            btn_run = gr.Button("🚀 Знайти іменники", variant="primary")
            error_output = gr.Markdown()
            
        with gr.Column(scale=1):
            
            text_output = gr.HighlightedText(
                label="Результат",
                combine_adjacent=True,
                show_legend=False,
                color_map={"Іменник": "blue"} 
            )

    gr.Markdown("---")
    gr.Markdown("### 🔍 Детальний аналіз слова")

    with gr.Row():
        with gr.Column(scale=1):
            noun_dropdown = gr.Dropdown(label="Оберіть знайдене слово")
            btn_details = gr.Button("Аналізувати")
        
        with gr.Column(scale=1):
            details_output = gr.Textbox(label="Результат аналізу", lines=10)

    # Логіка кнопок
    btn_run.click(
        fn=interface_process_text,
        inputs=[input_text],
        outputs=[text_output, noun_dropdown, error_output]
    )
    
    btn_details.click(
        fn=interface_analyze_word,
        inputs=[noun_dropdown],
        outputs=[details_output]
    )

    gr.Examples(
        examples=[
            ["Студент старанно виконує складне завдання."],
            ["Програмування розвиває логіку, мислення та креативність."],
            ["Київ — це місто каштанів."]
        ],
        inputs=[input_text]
    )

if __name__ == "__main__":
    demo.launch()