# Research note: tagging TiffinRocket reviews

## 1. What I compared
How I measured: I used the 600 labelled reviews in five rounds. Each round learned from 480 and tested on the other 120.

| Approach | Theme accuracy | Sentiment accuracy | Cost per 1,000 reviews | Notes |
| --- | --- | --- | --- | --- |
| Keywords and rules | 69.2% | 74.7% | 0.038 s, free | Easy to explain, misses new wording |
| Trained model (TF-IDF letter groups + logistic regression) | 87.3% | 85.3% | 0.172 s, free | Time is for tagging, not training |

I did not try an AI language model.

## 2. Labels
I used only the 600 labelled reviews and changed none of them. I did not use the unlabelled reviews.
Some labels look doubtful. "GREAT VALUE, RS 199 FOR 4 PIECES OF PANEER. THANKS A LOT" is marked negative, though it may be sarcasm.

## 3. What I chose and why
I chose the trained model. It is 18.1 points better on theme and 10.6 points better on sentiment.
It is slower, but 2,000 reviews a week still take under a second to tag, at no cost.

## 4. Where it goes wrong
- Two problems: "stone cold, plus staff attitude bahut kharab, plus 20 min delay" is labelled cold_food, guessed rude_staff.
- Sarcasm and hidden delay: "Amazing speed, my noodles took 75 minutes" is labelled late_delivery, guessed other.
- Hinglish and odd spelling: "itna paiiisa for this pizza" is labelled price, guessed other.

## 5. One number that shows it works
Theme accuracy of 87.3% on reviews the model did not learn from. Many reviews are worded alike, so real accuracy may be lower.
