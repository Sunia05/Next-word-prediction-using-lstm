"""
Sentiment Analysis Module
=========================
Analyzes whether a sentence is Positive, Negative, or Neutral
using a keyword-based approach (no extra libraries needed).

Author: Data Science Student
Purpose: Educational ML project demonstration
"""


class SentimentAnalyzer:
    """
    Analyzes the sentiment of a given sentence.

    Approach:
    ---------
    - Uses a list of positive and negative keywords
    - Counts how many positive vs negative words appear
    - Also handles negation words (e.g. "not good" = negative)
    - Returns: Positive, Negative, or Neutral with a confidence score
    """

    def __init__(self):
        # Positive words list
        self.positive_words = {
            "good", "great", "excellent", "amazing", "wonderful", "fantastic",
            "awesome", "brilliant", "outstanding", "superb", "perfect", "best",
            "love", "like", "enjoy", "happy", "glad", "pleased", "thankful",
            "grateful", "impressive", "effective", "efficient", "powerful",
            "useful", "helpful", "innovative", "advanced", "smart", "capable",
            "accurate", "fast", "reliable", "easy", "simple", "clean",
            "beautiful", "elegant", "strong", "successful", "win", "winning",
            "positive", "benefit", "improve", "improved", "improving",
            "enhance", "enhanced", "exciting", "interested", "interesting",
            "clear", "correct", "right", "true", "yes", "definitely",
            "absolutely", "certainly", "indeed", "well", "better", "best",
            "revolutionary", "transforming", "enables", "streamline",
            "scalable", "accelerate", "significant", "meaningful"
        }

        # Negative words list
        self.negative_words = {
            "bad", "terrible", "horrible", "awful", "poor", "worst",
            "hate", "dislike", "sad", "unhappy", "disappointed", "frustrated",
            "angry", "annoyed", "boring", "useless", "difficult", "hard",
            "fail", "failure", "error", "wrong", "incorrect", "false",
            "broken", "slow", "weak", "problem", "issue", "bug", "crash",
            "loss", "lose", "losing", "negative", "harm", "harmful",
            "danger", "dangerous", "risk", "risky", "complex", "confusing",
            "confused", "uncertain", "unclear", "inaccurate", "unreliable",
            "overfit", "overfitting", "memorizes", "inconsistencies",
            "errors", "noise", "missing", "lack", "limitation", "limited"
        }

        # Negation words — flip the sentiment of the next word
        self.negation_words = {
            "not", "no", "never", "neither", "nor", "cannot", "can't",
            "won't", "don't", "doesn't", "didn't", "isn't", "aren't",
            "wasn't", "weren't", "hardly", "barely", "scarcely"
        }

    def analyze(self, text):
        """
        Analyze sentiment of the given text.

        Parameters:
        -----------
        text : str
            Input sentence or paragraph

        Returns:
        --------
        dict with keys:
            - sentiment : "Positive", "Negative", or "Neutral"
            - score     : float from -1.0 (most negative) to +1.0 (most positive)
            - positive_count : int
            - negative_count : int
            - positive_words_found : list
            - negative_words_found : list
            - confidence : float (0 to 100 %)
        """
        if not text or not text.strip():
            return self._empty_result()

        words = text.lower().split()
        # Remove punctuation from each word
        clean_words = [w.strip(".,!?;:\"'()[]{}") for w in words]

        pos_found = []
        neg_found = []

        negation_active = False

        for i, word in enumerate(clean_words):
            if word in self.negation_words:
                negation_active = True
                continue

            is_positive = word in self.positive_words
            is_negative = word in self.negative_words

            if is_positive or is_negative:
                if negation_active:
                    # Flip: positive becomes negative and vice versa
                    if is_positive:
                        neg_found.append(f"not {word}")
                    else:
                        pos_found.append(f"not {word}")
                    negation_active = False
                else:
                    if is_positive:
                        pos_found.append(word)
                    else:
                        neg_found.append(word)
            else:
                # Negation only affects the immediately following sentiment word
                negation_active = False

        pos_count = len(pos_found)
        neg_count = len(neg_found)
        total = pos_count + neg_count

        # Calculate score in range -1.0 to +1.0
        if total == 0:
            score = 0.0
        else:
            score = (pos_count - neg_count) / total

        # Determine label
        if score > 0.1:
            sentiment = "Positive"
        elif score < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        # Confidence: how strongly skewed the result is
        if total == 0:
            confidence = 0.0
        else:
            confidence = abs(score) * 100

        return {
            "sentiment": sentiment,
            "score": round(score, 3),
            "positive_count": pos_count,
            "negative_count": neg_count,
            "positive_words_found": pos_found,
            "negative_words_found": neg_found,
            "confidence": round(confidence, 1),
            "total_sentiment_words": total
        }

    def _empty_result(self):
        return {
            "sentiment": "Neutral",
            "score": 0.0,
            "positive_count": 0,
            "negative_count": 0,
            "positive_words_found": [],
            "negative_words_found": [],
            "confidence": 0.0,
            "total_sentiment_words": 0
        }
