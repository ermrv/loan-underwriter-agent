import os

from typing import Optional, Dict, Any

from dotenv import load_dotenv

from pymongo import MongoClient

from pydantic import BaseModel, Field

from mcp.server.fastmcp import FastMCP


# =========================
# ENV + DB
# =========================

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

MONGO_DB = os.getenv("MONGO_DB")


client = MongoClient(MONGO_URI)

db = client[MONGO_DB]


# =========================
# MCP SERVER
# =========================

mcp = FastMCP("mongodb-server")


# =========================
# SCHEMAS
# =========================

class CustomerSchema(BaseModel):

    name: str

    aadhaar_last4: str

    phone: str


class SalarySchema(BaseModel):

    monthly_salary: int

    company_name: str


class BankSchema(BaseModel):

    avg_balance: int

    emi_count: int

    bounced_cheques: int


class RiskSchema(BaseModel):

    risk_score: int = 0

    status: str = "PENDING"

    remarks: Optional[str] = None


class LoanApplicationSchema(BaseModel):

    application_id: str

    customer: CustomerSchema

    salary_details: SalarySchema

    bank_details: BankSchema

    risk_analysis: RiskSchema = Field(
        default_factory=RiskSchema
    )


# =========================
# CREATE
# =========================

@mcp.tool()
def create_application(

    data: dict

):

    validated = LoanApplicationSchema(
        **data
    )

    result = db.loan_applications.insert_one(
        validated.model_dump()
    )

    return {
        "inserted_id": str(result.inserted_id)
    }


# =========================
# READ
# =========================

@mcp.tool()
def get_application(

    application_id: str

):

    document = db.loan_applications.find_one({

        "application_id": application_id
    })

    if not document:

        return None

    document["_id"] = str(document["_id"])

    return document


# =========================
# UPDATE ENTIRE FIELD
# =========================

@mcp.tool()
def update_application_field(

    application_id: str,

    field_name: str,

    value: Any

):

    result = db.loan_applications.update_one(

        {
            "application_id": application_id
        },

        {
            "$set": {
                field_name: value
            }
        }
    )

    return {

        "matched_count": result.matched_count,

        "modified_count": result.modified_count
    }


# =========================
# UPDATE NESTED FIELD
# =========================

@mcp.tool()
def update_nested_field(

    application_id: str,

    field_path: str,

    value: Any

):

    """
    Example field_path:

    customer.name
    risk_analysis.risk_score
    bank_details.avg_balance
    """

    result = db.loan_applications.update_one(

        {
            "application_id": application_id
        },

        {
            "$set": {
                field_path: value
            }
        }
    )

    return {

        "matched_count": result.matched_count,

        "modified_count": result.modified_count
    }


# =========================
# DELETE
# =========================

@mcp.tool()
def delete_application(

    application_id: str

):

    result = db.loan_applications.delete_one({

        "application_id": application_id
    })

    return {

        "deleted_count": result.deleted_count
    }


# =========================
# LIST
# =========================

@mcp.tool()
def list_applications():

    documents = list(
        db.loan_applications.find({})
    )

    for doc in documents:

        doc["_id"] = str(doc["_id"])

    return documents


# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":
    print("Manogo DB mcp server started")
    mcp.run(transport="sse", port=os.getenv("MONGODB_SERVER_PORT"))