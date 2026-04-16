import json
from datetime import datetime

class Ticket:
    def __init__(self, user_query, analysis_json, image_context=None):
        self.ticket_id = f"TICK-{int(datetime.now().timestamp())}"
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.user_query = user_query
        self.analysis = analysis_json
        self.image_context = image_context
        self.status = "Open"
        
    def to_dict(self):
        return {
            "id": self.ticket_id,
            "time": self.timestamp,
            "query": self.user_query,
            "type": self.analysis.get("issue_type", "General"),
            "urgency": self.analysis.get("urgency", "Low"),
            "sentiment": self.analysis.get("sentiment", "Neutral"),
            "action": self.analysis.get("recommended_action", "Resolve"),
            "summary": self.analysis.get("status_summary", "")
        }

def format_escalation_summary(ticket, llm_summary):
    """Formats the escalation summary for human agents."""
    return f"""
📢 **ESCALATION REPORT: {ticket.ticket_id}**
---
👤 **User Inquiry:** {ticket.user_query}
🔴 **Priority:** {ticket.analysis.get('urgency', 'Normal')}
🏷️ **Category:** {ticket.analysis.get('issue_type', 'General')}
---
🧠 **AI Analysis & Suggested Path:**
{llm_summary}
---
📅 *Escalated on: {ticket.timestamp}*
"""
