#!/usr/bin/env python3
from argparse import ArgumentParser
from datetime import datetime
from json import load
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor


def add_name_title(
    doc: Document,
    text: str,
    font_name="Aptos",
    bold=True,
    italic=True,
    size=Pt(18),
    rgb=RGBColor(68, 114, 196),
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = size
    run.font.name = font_name
    run.font.color.rgb = rgb


def add_characteristic_title(
    doc: Document,
    text: str,
    font_name="Aptos",
    bold=True,
    size=Pt(14),
    rgb=RGBColor(68, 114, 196),
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name
    run.font.color.rgb = rgb


def add_marked_item(
    doc: Document,
    text: str,
    status: str,
    font_name="Aptos",
    bold=True,
    size=Pt(12),
    is_last=False,
):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)

    if is_last:
        p.paragraph_format.space_after = Pt(10)
    else:
        p.paragraph_format.space_after = Pt(0)

    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name

    match status:
        case "negative":
            rgb = RGBColor(237, 92, 87)
        case "positive":
            rgb = RGBColor(0, 176, 80)
        case "neutral":
            rgb = RGBColor(191, 143, 0)
        case _:
            rgb = RGBColor(0, 0, 0)

    run.font.color.rgb = rgb


def add_commentary_title(
    doc: Document,
    text: str,
    font_name="Aptos",
    bold=True,
    size=Pt(14),
    rgb=RGBColor(68, 114, 196),
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name
    run.font.color.rgb = rgb


def add_commentary_text(
    doc: Document, text: str, font_name="Aptos", bold=False, size=Pt(12)
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name


def add_feedback_title(
    doc: Document,
    text: str,
    font_name="Aptos",
    bold=True,
    size=Pt(14),
    rgb=RGBColor(68, 114, 196),
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name
    run.font.color.rgb = rgb


def add_feedback_text(
    doc: Document, text: str, font_name="Aptos", bold=False, size=Pt(12)
):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = size
    run.font.name = font_name


def fill_document(doc: Document, data: dict):
    student_data = data["manager_feedback"]
    student_name: str = student_data["student_name"]
    student_age: int = student_data["age"]
    name_title = "{0} ({1} лет)".format(student_name.upper(), student_age)
    add_name_title(doc, name_title)

    characteristic_list = [
        {"title": "Теоретические знания", "items": student_data["theory_knowledge"]},
        {"title": "Практические навыки", "items": student_data["practical_skills"]},
        {"title": "Самостоятельность", "items": student_data["independence"]},
        {"title": "Работа с ошибками", "items": student_data["error_handling"]},
        {
            "title": "Уровень старания и вовлечённости",
            "items": student_data["effort_engagement"],
        },
        {"title": "Динамика обучения", "items": student_data["learning_dynamics"]},
        {"title": "Рабочая дисциплина", "items": student_data["discipline"]},
        {"title": "Итог", "items": student_data["summary"]},
    ]
    for block in characteristic_list:
        add_characteristic_title(doc, block["title"])

        items = block["items"]
        for i in range(len(items) - 1):
            item = items[i]
            add_marked_item(doc, item["value"], item["type"])
        add_marked_item(
            doc,
            items[len(items) - 1]["value"],
            items[len(items) - 1]["type"],
            is_last=True,
        )

    add_commentary_title(doc, "КОММЕНТАРИИ")
    add_commentary_text(doc, student_data["comments"])

    student_feedback = data["student_feedback"]
    add_feedback_title(doc, "ОТЗЫВ, ОТПРАВЛЕННЫЙ СТУДЕНТУ")
    add_feedback_text(doc, student_feedback[0])
    add_feedback_text(doc, student_feedback[1])
    add_feedback_text(doc, student_feedback[2])


def init_convert(input_file_path, output_dir_path):
    try:
        with open(input_file_path, "r", encoding="utf-8") as f:
            data = load(f)
            document = Document()
            fill_document(document, data)
            student_data = data["manager_feedback"]
            output_file_name = (
                "_".join(student_data["student_name"].split())
                + "-"
                + datetime.now().strftime("%Y-%m-%d")
                + ".docx"
            )
            output_path_file = output_dir_path / output_file_name
            document.save(output_path_file)
            print(f"Word document created: {output_path_file}")
    except FileNotFoundError as e:
        print(e)


def main():
    parser = ArgumentParser(description="Converts structed json file to docx file.")
    parser.add_argument("path", help="Path to json file.")
    parser.add_argument("--json_parent_name_on", action="store_true", dest="is_json_parent_name_on",
                        help="Enable creation of a folder whose name matches the parent directory of the input JSON file")
    parser.add_argument(
        "--dir",
        type=Path,
        default=Path("feedbacks/output"),
        help="Path to output directory. Default path: ./output",
    )

    args = parser.parse_args()
    input_file_path = Path(args.path)
    directory: Path = args.dir
    if args.is_json_parent_name_on:
        directory = directory / input_file_path.parent.name
    directory = directory.resolve()

    try:
        directory.mkdir(parents=True, exist_ok=True)
        init_convert(input_file_path, directory)
    except FileExistsError as e:
        print(e)


if __name__ == "__main__":
    main()
