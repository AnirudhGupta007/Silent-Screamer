## Hume all emotions(48):

-Unique emotions: [48]
['Admiration', 'Adoration', 'Aesthetic Appreciation', 'Amusement', 'Anger', 'Anxiety', 'Awe', 'Awkwardness', 'Boredom', 'Calmness', 'Concentration', 'Confusion', 'Contemplation', 'Contempt', 'Contentment', 'Craving', 'Desire', 'Determination', 'Disappointment', 'Disgust', 'Distress', 'Doubt', 'Ecstasy', 'Embarrassment', 'Empathic Pain', 'Entrancement', 'Envy', 'Excitement', 'Fear', 'Guilt', 'Horror', 'Interest', 'Joy', 'Love', 'Nostalgia', 'Pain', 'Pride', 'Realization', 'Relief', 'Romance', 'Sadness', 'Satisfaction', 'Shame', 'Surprise (negative)', 'Surprise (positive)', 'Sympathy', 'Tiredness', 'Triumph']

## Leonardo API Status emxplanation:

-id: Your unique Leonardo user ID.
-username: Your account's username.
-Token Balances (used for generating images via the API)
-paidTokens 0 — You haven't purchased any extra tokens yet.
-subscriptionTokens 150 — These are general tokens you got with your subscription.
-subscriptionGptTokens 100 — Tokens for GPT-based features (text-generation/chat/etc).
-subscriptionModelTokens 0 — No special model tokens are currently assigned.
-apiConcurrencySlots 10 — You can make up to 10 parallel API image generation requests.
-apiPaidTokens None — You haven’t bought extra API-specific tokens.
-apiSubscriptionTokens 25000 — API tokens available under your plan (used for generations).
-apiPlanTokenRenewalDate 2025-06-23 — Tokens will reset/renew on this date.

## Ngrok:

-uvicorn main:app --host 0.0.0.0 --port 8080
-ngrok http 8080

## Build docker:

-docker build -t silent-screamer-ai-app .
-docker save -o silent-screamer-ai-app.tar silent-screamer-ai-app
