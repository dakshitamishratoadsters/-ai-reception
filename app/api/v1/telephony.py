# import os

# from fastapi import APIRouter, Request
# from fastapi.responses import Response

# from dotenv import load_dotenv
# from groq import Groq

# from twilio.twiml.voice_response import (
#     VoiceResponse,
#     Gather
# )



# router = APIRouter()


# @router.post("/voice")
# async def voice():

#     print("🔥 CALL RECEIVED")

#     response = VoiceResponse()

#     gather = Gather(
#         input="speech",
#         action="/process-speech",
#         method="POST",
        
#     )

#     gather.say(
#         "Hello. Welcome to XYZ Hotel. "
#         "How can I help you today?"
#     )

#     response.append(gather)

#     return Response(
#         content=str(response),
#         media_type="text/xml"
#     )


# @router.post("/process-speech")
# async def process_speech(request: Request):

#     print("🔥 PROCESS SPEECH HIT")

#     form_data = await request.form()

#     user_speech = form_data.get(
#         "SpeechResult",
#         ""
#     )

#     print(f"USER SAID: {user_speech}")

#     groq_api_key = os.getenv("GROQ_API_KEY")

#     if not groq_api_key:

#         response = VoiceResponse()

#         response.say(
#             "Groq API key is not configured."
#         )

#         return Response(
#             content=str(response),
#             media_type="text/xml"
#         )

#     client = Groq(
#         api_key=groq_api_key
#     )

#     ai_response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[
#             {
#                 "role": "system",
#                 "content": (
#                     "You are an AI hotel receptionist. "
#                     "Answer politely and briefly."
#                 )
#             },
#             {
#                 "role": "user",
#                 "content": user_speech
#             }
#         ]
#     )

#     answer = (
#         ai_response
#         .choices[0]
#         .message
#         .content
#     )

#     print(f"AI RESPONSE: {answer}")

#     response = VoiceResponse()

#     response.say(answer)

#     return Response(
#         content=str(response),
#         media_type="text/xml"
#     )