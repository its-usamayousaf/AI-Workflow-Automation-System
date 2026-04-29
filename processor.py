from src.classifier import EmailClassifier
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

classifier = EmailClassifier()

def process_email(email_text):
    try:
        category = classifier.predict(email_text)

        # Decision logic
        if category == "Complaint":
            action = "Escalate to support team"
        elif category == "Inquiry":
            action = "Send information response"
        else:
            action = "Store as feedback"

        result = {
            "input": email_text,
            "category": category,
            "action": action
        }

        logging.info(f"Processed email: {result}")

        return result

    except Exception as e:
        logging.error(f"Error processing email: {str(e)}")
        return {"error": str(e)}