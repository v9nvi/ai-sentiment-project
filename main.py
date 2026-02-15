from textblob import TextBlob

print("Welcome to the AI Sentiment Analyzer!")
print("Type a sentence and I will tell you if it's Positive or Negative.")
print("Type 'exit' to quit.")

while True:
    user_input = input("\nEnter your sentence: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    analysis = TextBlob(user_input)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        print("Sentiment: Positive 😊")
    elif polarity < 0:
        print("Sentiment: Negative 😠")
    else:
        print("Sentiment: Neutral 😐")
