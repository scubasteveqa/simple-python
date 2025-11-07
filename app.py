from shiny import App, render, ui

# Simple UI with just a text input and output
app_ui = ui.page_fluid(
    ui.h2("Simple Shiny App"),
    ui.input_text("name", "Enter your name:", value="World"),
    ui.output_text("greeting")
)

def server(input, output, session):
    @render.text
    def greeting():
        return f"Hello, {input.name()}!"

app = App(app_ui, server)
