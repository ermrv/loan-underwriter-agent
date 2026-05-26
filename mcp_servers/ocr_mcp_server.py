import pdfplumber
import pytesseract
import os
from PIL import Image

from dotenv import load_dotenv

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ocr-server",port=9091)


@mcp.tool()
def extract_pdf_text(path: str) -> str:

    full_text = []

    with pdfplumber.open(path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:

                full_text.append(text)

    return "\n".join(full_text)


@mcp.tool()
def extract_image_text(path: str) -> str:

    image = Image.open(path)

    text = pytesseract.image_to_string(image)

    return text


@mcp.tool()
def ocr_confidence(path: str) -> float:

    image = Image.open(path)

    data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)

    confidences = []

    for conf in data["conf"]:

        if conf != "-1":

            confidences.append(float(conf))

    if not confidences:

        return 0

    return sum(confidences) / len(confidences)


if __name__ == "__main__":
    print("OCR mcp server started")
    mcp.run(transport="sse")
