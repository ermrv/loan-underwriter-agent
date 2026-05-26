# app/nodes/extraction_node.py

from app.mcp_clients.client_registry import ocr_mcp


async def extraction_node(state):

    # ====================================
    # AADHAAR OCR
    # ====================================

    aadhaar_result = await ocr_mcp.post(
        "extract_image_text",
        {
            "path": state["aadhaar_path"]
        }
    )

    # ====================================
    # SALARY OCR
    # ====================================

    salary_result = await ocr_mcp.call_tool(

        "extract_pdf_text",

        {
            "path": state["salary_slip_path"]
        }
    )

    # ====================================
    # BANK OCR
    # ====================================

    bank_result = await ocr_mcp.call_tool(

        "extract_pdf_text",

        {
            "path": state["bank_statement_path"]
        }
    )

    # ====================================
    # UPDATE STATE
    # ====================================

    state["aadhaar_raw_text"] = (
        aadhaar_result.content[0].text
    )

    state["salary_raw_text"] = (
        salary_result.content[0].text
    )

    state["bank_raw_text"] = (
        bank_result.content[0].text
    )

    return state