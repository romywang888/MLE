from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import os
import openai

app = FastAPI(title="AI Chatbot Service", version="1.0.0")

# OpenAI configuration
openai.api_key = os.getenv("OPENAI_API_KEY", "")

# Knowledge base for driver training school
KNOWLEDGE_BASE = """
Driver Training School Information:

1. COURSES OFFERED:
   - Beginner Driving Course: 20 hours of instruction, includes theory and practical driving
   - Defensive Driving Course: Advanced techniques for safe driving
   - Highway Driving Course: Learn to drive confidently on highways
   - Parallel Parking Mastery: Perfect your parking skills
   - Night Driving Course: Learn safe night driving techniques

2. PRICING:
   - Beginner Course: $500 (includes 20 hours)
   - Defensive Driving: $300 (10 hours)
   - Highway Driving: $200 (8 hours)
   - Parallel Parking: $150 (5 hours)
   - Night Driving: $180 (6 hours)

3. REQUIREMENTS:
   - Minimum age: 16 years with parental consent, 18 years without
   - Valid learner's permit or driver's license
   - Medical fitness certificate

4. SCHEDULE:
   - Classes available Monday to Saturday
   - Morning slots: 8 AM - 12 PM
   - Afternoon slots: 1 PM - 5 PM
   - Evening slots: 6 PM - 8 PM

5. INSTRUCTORS:
   - All instructors are certified and have 10+ years of experience
   - Friendly and patient teaching approach
   - Multilingual instructors available

6. BOOKING PROCESS:
   - Register online or call us
   - Choose your preferred course and schedule
   - Make payment online or in-person
   - Receive confirmation email with details

7. CANCELLATION POLICY:
   - Free cancellation up to 24 hours before class
   - 50% refund for cancellations within 24 hours
   - No refund for no-shows

8. CONTACT:
   - Phone: (555) 123-4567
   - Email: info@driverschool.com
   - Address: 123 Main Street, City, State 12345
   - Hours: Mon-Sat 8 AM - 6 PM

9. VEHICLES:
   - Modern, well-maintained vehicles
   - Dual-control cars for safety
   - Both manual and automatic transmission available

10. SUCCESS RATE:
    - 95% of students pass their driving test on first attempt
    - Over 10,000 satisfied students trained
"""

# In-memory conversation history
conversations_db = {}

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    user_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    timestamp: datetime

class ConversationHistory(BaseModel):
    conversation_id: str
    messages: List[ChatMessage]
    user_id: Optional[str]
    created_at: datetime

@app.get("/")
async def root():
    return {"message": "AI Chatbot Service", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "chatbot-service"}

def generate_response(message: str, conversation_history: List[ChatMessage]) -> str:
    """
    Generate AI response using OpenAI API or fallback to rule-based responses
    """
    # Check if OpenAI API key is configured
    if openai.api_key and openai.api_key != "":
        try:
            messages = [
                {
                    "role": "system",
                    "content": f"""You are a helpful assistant for a driver training school.
                    Use the following information to answer questions accurately:

                    {KNOWLEDGE_BASE}

                    Be friendly, professional, and helpful. If you don't know something,
                    suggest contacting the school directly."""
                }
            ]

            # Add conversation history
            for msg in conversation_history[-5:]:  # Last 5 messages for context
                messages.append({"role": msg.role, "content": msg.content})

            # Add current message
            messages.append({"role": "user", "content": message})

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )

            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI API error: {e}")
            # Fall through to rule-based system

    # Fallback: Rule-based responses
    message_lower = message.lower()

    if any(word in message_lower for word in ["price", "cost", "fee", "how much"]):
        return """Our course pricing:
- Beginner Course: $500 (20 hours)
- Defensive Driving: $300 (10 hours)
- Highway Driving: $200 (8 hours)
- Parallel Parking: $150 (5 hours)
- Night Driving: $180 (6 hours)

Would you like to know more about any specific course?"""

    elif any(word in message_lower for word in ["course", "class", "lesson", "program"]):
        return """We offer several courses:
1. Beginner Driving Course - Perfect for new drivers
2. Defensive Driving - Advanced safety techniques
3. Highway Driving - Confidence on highways
4. Parallel Parking Mastery - Perfect your parking
5. Night Driving - Safe night driving skills

Which course interests you?"""

    elif any(word in message_lower for word in ["schedule", "time", "when", "availability"]):
        return """Our schedule:
- Monday to Saturday
- Morning: 8 AM - 12 PM
- Afternoon: 1 PM - 5 PM
- Evening: 6 PM - 8 PM

What time works best for you?"""

    elif any(word in message_lower for word in ["book", "register", "enroll", "sign up"]):
        return """To book a course:
1. Choose your preferred course
2. Select a convenient schedule
3. Complete registration online or call (555) 123-4567
4. Make payment
5. Receive confirmation email

Would you like help choosing a course?"""

    elif any(word in message_lower for word in ["requirement", "need", "prerequisite"]):
        return """Requirements:
- Minimum age: 16 (with parental consent) or 18
- Valid learner's permit or driver's license
- Medical fitness certificate

Do you meet these requirements?"""

    elif any(word in message_lower for word in ["cancel", "refund"]):
        return """Cancellation Policy:
- Free cancellation 24+ hours before class
- 50% refund within 24 hours
- No refund for no-shows

Need to cancel a booking?"""

    elif any(word in message_lower for word in ["contact", "phone", "email", "address"]):
        return """Contact us:
📞 Phone: (555) 123-4567
📧 Email: info@driverschool.com
📍 Address: 123 Main Street, City, State 12345
🕐 Hours: Mon-Sat, 8 AM - 6 PM

How can we help you?"""

    elif any(word in message_lower for word in ["instructor", "teacher"]):
        return """Our instructors:
- All certified professionals
- 10+ years of experience
- Patient and friendly approach
- Multilingual options available

Would you like to know more about our courses?"""

    else:
        return """I'm here to help you with information about our driver training school!

I can answer questions about:
- Course offerings and pricing
- Schedules and availability
- Booking process
- Requirements
- Instructors
- Contact information

What would you like to know?"""

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    conversation_id = request.conversation_id or f"conv_{len(conversations_db) + 1}"

    # Get or create conversation history
    if conversation_id in conversations_db:
        conversation = conversations_db[conversation_id]
    else:
        conversation = ConversationHistory(
            conversation_id=conversation_id,
            messages=[],
            user_id=request.user_id,
            created_at=datetime.utcnow()
        )
        conversations_db[conversation_id] = conversation

    # Add user message to history
    conversation.messages.append(
        ChatMessage(role="user", content=request.message)
    )

    # Generate AI response
    ai_response = generate_response(request.message, conversation.messages)

    # Add AI response to history
    conversation.messages.append(
        ChatMessage(role="assistant", content=ai_response)
    )

    return ChatResponse(
        response=ai_response,
        conversation_id=conversation_id,
        timestamp=datetime.utcnow()
    )

@app.get("/conversations/{conversation_id}", response_model=ConversationHistory)
async def get_conversation(conversation_id: str):
    if conversation_id not in conversations_db:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversations_db[conversation_id]

@app.delete("/conversations/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_conversation(conversation_id: str):
    if conversation_id not in conversations_db:
        raise HTTPException(status_code=404, detail="Conversation not found")
    del conversations_db[conversation_id]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
