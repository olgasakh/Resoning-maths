from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import math


def draw_fraction_circle(c, x, y, n, d, r=34):
    c.circle(x, y, r)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(x, y + 8, str(n))
    c.line(x - 14, y, x + 14, y)
    c.drawCentredString(x, y - 20, str(d))


def draw_label_box(c, x, y, label):
    w, h = 165, 26
    c.rect(x, y, w, h)
    c.line(x + w - 52, y, x + w - 52, y + h)
    c.setFont("Helvetica", 10)
    c.drawString(x + 8, y + 8, label)


def draw_words_box(c, x, y):
    w, h = 190, 42
    c.roundRect(x, y, w, h, 8)
    c.setFont("Helvetica", 11)
    c.drawCentredString(x + w / 2, y + h - 14, "Scrivi in parole:")
    c.line(x + 12, y + 12, x + w - 12, y + 12)


def draw_compare_double(c, x, y):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 48, "Confronta:")

    # riga 1
    c.circle(x + 28, y, 15)
    c.circle(x + 138, y, 15)
    c.drawCentredString(x + 138, y - 4, "1/2")
    c.line(x + 68, y - 20, x + 98, y - 20)

    # riga 2
    y2 = y - 48
    c.circle(x + 28, y2, 15)
    c.circle(x + 138, y2, 15)
    c.drawCentredString(x + 138, y2 - 4, "1")
    c.line(x + 68, y2 - 20, x + 98, y2 - 20)


def draw_compare_single(c, x, y):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 32, "Confronta con 1:")
    c.circle(x + 28, y, 15)
    c.circle(x + 138, y, 15)
    c.drawCentredString(x + 138, y - 4, "1")
    c.line(x + 68, y - 20, x + 98, y - 20)


def draw_collection_only(c, x, y, d):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 60, "Colora la frazione della collezione:")

    r = 12
    spacing_x = 36
    spacing_y = 40

    if d <= 5:
        rows = 1
        for i in range(d):
            c.circle(x + i * spacing_x, y, r)
    else:
        rows = 2
        cols = math.ceil(d / 2)
        for i in range(d):
            col = i % cols
            row = i // cols
            c.circle(x + col * spacing_x, y - row * spacing_y, r)

    return rows


def draw_area_only(c, x, y, d):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 56, "Colora il modello di area:")

    w = 220
    h = 52
    pw = w / d

    for i in range(d):
        c.rect(x + i * pw, y, pw, h)


def draw_area_improper(c, x, y, d):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 106, "Colora il modello di area:")

    unit_w = 200
    h = 76
    pw = unit_w / d

    # Due unità complete affiancate (0..2)
    for unit in range(2):
        unit_x = x + unit * unit_w
        for i in range(d):
            c.rect(unit_x + i * pw, y, pw, h)


def draw_number_line(c, x, y, d, proper=True):
    c.setFont("Helvetica", 11)
    c.drawString(x, y + 28, "Rappresenta la frazione sulla linea dei numeri:")

    w = 420
    c.line(x, y, x + w, y)

    parts = d if proper else d * 2
    step = w / parts

    for i in range(parts + 1):
        tx = x + i * step
        tick = 10 if i == 0 or i == parts or (not proper and i == d) else 6
        c.line(tx, y - tick / 2, tx, y + tick / 2)

        c.setFont("Helvetica", 9)
        if proper:
            if i == 0:
                c.drawCentredString(tx, y - 15, "0")
            elif i == d:
                c.drawCentredString(tx, y - 15, "1")
        else:
            if i == 0:
                c.drawCentredString(tx, y - 15, "0")
            elif i == d:
                c.drawCentredString(tx, y - 15, "1")
            elif i == parts:
                c.drawCentredString(tx, y - 15, "2")


def generate(n, d, filename="fraction_sheet.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    W, H = A4

    margin = 36
    content_w = W - 2 * margin
    c.rect(margin, margin, content_w, H - 2 * margin)

    # griglia verticale coerente
    y_title = H - 72
    y_top_row = H - 172
    y_type = H - 252
    y_compare = H - 336
    y_models = H - 470

    # griglia orizzontale coerente
    col_left = margin + 28
    col_center = W / 2
    col_right = W - margin - 218

    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(W / 2, y_title, "Frazione del giorno")

    draw_label_box(c, col_left, y_top_row, "Numeratore")
    draw_label_box(c, col_left, y_top_row - 34, "Denominatore")

    c.setFont("Helvetica", 12)
    c.drawCentredString(col_center, y_top_row + 44, "La mia frazione è:")
    draw_fraction_circle(c, col_center, y_top_row + 2, n, d)

    draw_words_box(c, col_right, y_top_row - 4)

    c.setFont("Helvetica", 11)
    c.drawString(col_right, y_type, "Tipo di frazione:")
    c.line(col_right, y_type - 16, col_right + 182, y_type - 16)

    proper = n < d

    if proper:
        draw_compare_double(c, col_left, y_compare)

        # Due modelli sulla stessa riga
        rows = draw_collection_only(c, col_left, y_models, d)
        draw_area_only(c, col_center + 70, y_models - 10, d)

        line_y = y_models - 125 - (rows - 1) * 36
        draw_number_line(c, col_left, line_y, d, proper=True)

    else:
        draw_compare_single(c, col_left, y_compare)

        area_y = y_models - 46
        draw_area_improper(c, col_left, area_y, d)
        draw_number_line(c, col_left, area_y - 46, d, proper=False)

    c.save()
    print("PDF creato")


if __name__ == "__main__":
    generate(2, 6)
