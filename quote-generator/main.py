# A simple random quote generator that prints a random quote from a list of quotes.
import random

quotes = [

    ("It's not about being chosen. It's about chosing yourself so completely that the wrong people can no longer reach you." , "- Unknown"),
    ("Do not lose your good heart because of someone else's actions; only learn to take precautions." , "- Unknown"),
    ("People are trapped in history, when history is trapped in them." , "- Unknown"),
    ("Stop choosing potential over peace, and calling it loyalty." , "- Unknown"),
    ("People give you what they are, not what you deserve. What you deserve you give to yourself." , "- Unknown"),
    ("The more you try to become someone, the more unauthentic you become." , "- Shi heng Yin"),
    ("Call me if you need backup in an arguement, I was built for intellectual combat." , "- Unknown"),
    ("An untouchable man/woman is only for another untouhable man/woman. You can't attract what you're not. You can't demand a standard that you don't meet. You can't require excellence from someone, while operating in mediocrity yourself." , "- Unknown"),
    ("Letting people be wrong about you or a situation while keeping your peace and focus is he most misunderstood power move you will ever make." , "- Morgan Richard Olivier"),
    ("Not everyone has access to me. I prefer peace over attention." , "- Unknown"),
    ("Be the reason why people believe in beautiful souls, kind hearts, and good energy." , "- Unknown"),
    ("Do your best until you know better, then when you know better, do better." , "- Maya Angelou")
]

def get_random_quote():
    """Returns a random quote from the list of quotes."""
    quote, author = random.choice(quotes)
    return f"{quote} {author} "

if __name__ == "__main__":
    print(get_random_quote())
