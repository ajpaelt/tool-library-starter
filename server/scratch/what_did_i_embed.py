from data.loans import loans
from data.members import members
from data.tools import tools


# A careless way of turning loan records into text for embedding
def loan_to_text(loan):
    tool = next(t for t in tools if t["id"] == loan["tool_id"])
    member = next(m for m in members if m["id"] == loan["member_id"])
    status = f"returned {loan['returned_date']}" if loan["returned_date"] else f"due back {loan['due_date']}"
    return f"{tool['name']} borrowed by {member['name']} ({member['email']}) on {loan['borrowed_date']}, {status}"


loan_texts = [loan_to_text(loan) for loan in loans]

print(loan_texts[:3])