# from django.shortcuts import render
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json

# from .bot_logic import get_bot_response as get_logic_response


# def index(request):
#     """
#     Render the main chatbot interface.
#     """
#     return render(request, 'chatbot.html')

# @csrf_exempt
# def get_bot_response_api(request):
#     """Handle AJAX POST requests from chatbot UI and return the bot's response."""
#     if request.method != 'POST':
#         return JsonResponse({'response': 'Method not allowed.', 'confidence': 0.0, 'image': None}, status=405)

#     try:
#         data = json.loads(request.body.decode('utf-8') or '{}')
#         user_message = data.get('message', '').strip()

#         if not user_message:
#             return JsonResponse({'response': "Please type a message.", 'confidence': 1.0, 'image': None})

#         # Get response from bot logic
#         response_data = get_logic_response(user_message)

#         # Ensure dict with all keys
#         if not isinstance(response_data, dict):
#             response_data = {'response': str(response_data), 'confidence': 0.8, 'image': None}
#         else:
#             response_data.setdefault('confidence', 0.8)
#             response_data.setdefault('image', None)

#         return JsonResponse(response_data)

#     except json.JSONDecodeError:
#         print("⚠️ Invalid JSON received.")
#         return JsonResponse({'response': 'Invalid request format.', 'confidence': 0.0, 'image': None}, status=400)
#     except Exception as e:
#         print(f"💥 Internal Server Error: {e}")
#         return JsonResponse({
#             'response': "An internal server error occurred. Please try again later.",
#             'confidence': 0.0,
#             'image': None
#         }, status=500)

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from .bot_logic import get_bot_response as get_logic_response


def index(request):
    """Render the main chatbot interface."""
    return render(request, 'chatbot.html')


@csrf_exempt
def get_bot_response_api(request):
    """Handle AJAX POST requests from chatbot UI and return the bot's response."""
    if request.method != 'POST':
        return JsonResponse({'response': 'Method not allowed.', 'confidence': 0.0, 'image': None}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8') or '{}')
        user_message = data.get('message', '').strip().lower()

        if not user_message:
            return JsonResponse({'response': "Please type a message.", 'confidence': 1.0, 'image': None})

        # 🔍 LOCATION-RELATED TRIGGER WORDS
        location_keywords = [
            "where is the college", "location", "place", "situated", "address",
            "how to reach", "map", "campus location", "college located"
        ]


        if any(keyword in user_message for keyword in location_keywords):
            map_embed = (
                "<b>KMEA Engineering College Location:</b><br>"
                "Edathala, Aluva, Kerala, India<br><br>"
                '<iframe '
                'src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3928.5489617154653!2d76.37701320981326!3d10.054027672062812!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3b080bef5afc9553%3A0xa27dba956ef9e88!2sKMEA%20Engineering%20College!5e0!3m2!1sen!2sin!4v1759853955907!5m2!1sen!2sin" '
                'width="100%" height="200" style="border:0;border-radius:10px;" '
                'allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade">'
                '</iframe><br>'
                '<a href="https://maps.app.goo.gl/X7a5MAvn8rS19xL66" '
                'target="_blank" style="display:inline-block;margin-top:8px;padding:8px 16px;'
                'background-color:#007bff;color:white;border-radius:6px;text-decoration:none;'
                'font-weight:500;">📍 View on Google Maps</a>'
            )
            return JsonResponse({
                'response': map_embed,
                'confidence': 1.0,
            })

        # 🧠 Otherwise, get normal response from bot logic
        response_data = get_logic_response(user_message)

        # Ensure dict with required keys
        if not isinstance(response_data, dict):
            response_data = {'response': str(response_data), 'confidence': 0.8, 'image': None}
        else:
            response_data.setdefault('confidence', 0.8)
            response_data.setdefault('image', None)

        return JsonResponse(response_data)

    except json.JSONDecodeError:
        print("⚠️ Invalid JSON received.")
        return JsonResponse({'response': 'Invalid request format.', 'confidence': 0.0, 'image': None}, status=400)
    except Exception as e:
        print(f"💥 Internal Server Error: {e}")
        return JsonResponse({
            'response': "An internal server error occurred. Please try again later.",
            'confidence': 0.0,
            'image': None
        }, status=500)
