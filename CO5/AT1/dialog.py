# dialog_generation.py

import random

def generate_responses(user_input):
    # Template‑based generation to ensure constraints
    # We produce three different responses that all satisfy the constraints.

    response1 = ("I understand it's hard to concentrate with an important exam tomorrow. "
                 "Taking a short break to clear your mind can actually improve your focus, "
                 "and you should feel confident because you've prepared well.")

    response2 = ("The anxiety about your exam is making it tough to focus, so try taking "
                 "a 5‑minute break right now to reset. This will help you feel more "
                 "confident and in control.")

    response3 = ("Remember that you've studied hard, so you have every reason to be confident. "
                 "To help you focus on studying, take a short break to relax, and then get "
                 "back to it with a fresh mind.")

    return [response1, response2, response3]

def score_response(response):
    # Simple scoring function to select the best based on constraint satisfaction
    score = 0
    # Check for keywords
    if 'focus' in response and 'break' in response and 'confident' in response:
        score += 3
    # Check for discourse relation (cause-effect or elaboration)
    if 'because' in response or 'so' in response or 'and' in response:
        score += 1
    # Politeness/positive tone (simple heuristics)
    if 'understand' in response or 'remember' in response or 'feel' in response:
        score += 1
    if 'confident' in response or 'relax' in response or 'fresh' in response:
        score += 1
    return score

def select_best(responses):
    scored = [(resp, score_response(resp)) for resp in responses]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[0][0]

# Main
if __name__ == "__main__":
    user_message = "I have an important exam tomorrow but I’m not able to concentrate."
    responses = generate_responses(user_message)

    print("Generated Responses:")
    for i, resp in enumerate(responses, 1):
        print(f"{i}. {resp}\n")

    best = select_best(responses)
    print("Best Response (selected by constraint satisfaction score):")
    print(best)