from src.graph.builder import app
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime


def report_in_word(text, file_name=None):
    if not file_name:
        data = datetime.now().strftime("%Y-%m-%d_%H-%M")
        file_name = f"Relatorio_IA_{data}.docx"

    doc = Document()
    doc.add_heading("Relatório gerado", level=1)
    doc.add_paragraph("")

    for line in text.split("\n"):
        if line.strip():
            if line.strip().startswith("**") and line.strip().endswith("**"):
                title = line.strip("* ")
                doc.add_heading(title, level=2)
            else:
                doc.add_paragraph(line)

    doc.save(file_name)
    print(f"\n Relatório salvo com sucesso em: {file_name}\n")


def report_in_pdf(text, file_name=None):
    if not file_name:
        data = datetime.now().strftime("%Y-%m-%d_%H-%M")
        file_name = f"Relatorio_IA_{data}.pdf"

    c = canvas.Canvas(file_name, pagesize=A4)
    largura, altura = A4
    y = altura - 50

    for line in text.split("\n"):
        if line.strip():
            c.drawString(50, y, line[:110])  
            y -= 15
            if y < 50:  
                c.showPage()
                y = altura - 50

    c.save()
    print(f"\n Relatório salvo com sucesso em: {file_name}\n")


def main():
    topic = input("Digite o tema para gerar o relatório completo: ")

    initial_state = {
        "input": topic,
        "plan": [],
        "research_data": {},
        "final_report": ""
    }

    final_state = app.invoke(initial_state)
    final_report = final_state['final_report']

    if hasattr(final_report, "content"):
        final_report = final_report.content
    elif callable(final_report):
        final_report = final_report()

    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print("\n\nRelatório final concluído ! \n")
    print(final_report)


    print("\nEscolha o formato para salvar o relatório:")
    print("1 Word (.docx)")
    print("2 PDF (.pdf)")
    print("3 Ambos")
    escolha = input("Digite o número da opção desejada: ").strip()

    if escolha == "1":
        report_in_word(final_report)
    elif escolha == "2":
        report_in_pdf(final_report)
    elif escolha == "3":
        report_in_word(final_report)
        report_in_pdf(final_report)
    else:
        print("Opção inválida. Nenhum arquivo foi salvo.")


if __name__ == "__main__":
    main()
