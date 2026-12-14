"""Dữ liệu tiếng Anh dùng chung cho các lab Chương 01.

ENGLISH_FREQ: tần suất chữ cái tiếng Anh (phần trăm), bảng thường dùng của R. Lewand,
*Cryptological Mathematics*, MAA 2000.
SAMPLE_TEXT, TRAIN_TEXT: hai đoạn văn tiếng Anh viết riêng cho khoá học (không trích sách),
một đoạn để mã hoá rồi phá, một đoạn để lấy thống kê cặp chữ (bigram).
"""
import math
import string

ALPHABET = string.ascii_uppercase

ENGLISH_FREQ = {
    "A": 8.167, "B": 1.492, "C": 2.782, "D": 4.253, "E": 12.702, "F": 2.228, "G": 2.015,
    "H": 6.094, "I": 6.966, "J": 0.153, "K": 0.772, "L": 4.025, "M": 2.406, "N": 6.749,
    "O": 7.507, "P": 1.929, "Q": 0.095, "R": 5.987, "S": 6.327, "T": 9.056, "U": 2.758,
    "V": 0.978, "W": 2.360, "X": 0.150, "Y": 1.974, "Z": 0.074,
}

SAMPLE_TEXT = """
The study of secret writing is very old. Soldiers, merchants and lovers have always wanted
to send messages that only the right reader could understand. For a long time the methods
were simple: replace each letter by another letter, or move the letters around according to
a rule that both sides had agreed on before. Such methods look strong to someone who sees them
for the first time, because the text turns into a jumble of letters with no visible meaning.
Yet every language leaves traces. In English the letter E is the most common, followed by
T, A and O, while letters such as Q, J and Z are rare. A careful reader who counts the letters
of a long message can therefore guess which symbol stands for E and which stands for T, and
from there the rest of the message slowly appears. This is the method that the early Arab
scholars described more than a thousand years ago, and it still works against any cipher that
always turns the same plain letter into the same secret letter. The lesson for the designer is
clear: hiding the letters is not enough when the pattern of the letters stays the same. A good
cipher must break the link between the frequencies of the plain text and the frequencies of
the secret text, and it must do so even when the enemy knows exactly how the machine works.
Modern ciphers reach this goal by mixing every bit of the key with every bit of the message
many times, so that a change of one letter changes about half of the output.
"""

TRAIN_TEXT = """
When people talk about the weather they often say that it was the hottest summer they can
remember, or that the rain did not stop for the whole week. These stories are part of daily
life in every country. Children learn early that clouds bring rain and that the wind can turn
cold at night. Farmers watch the sky every morning and decide what to plant and when to bring
in the harvest. In the city the weather changes the traffic, the prices at the market and the
mood of the people on the street. A good forecast is therefore worth a great deal of money,
and the work of the people who make it has become a science of its own. They collect numbers
from thousands of stations, from ships at sea and from satellites far above the earth, and
they feed these numbers into large computers that solve the equations of the air and the
water. The result is never perfect, but it is much better than it was fifty years ago, and
most of the time it is good enough to tell us whether we should take an umbrella when we
leave the house in the morning. There is still a lot that we do not know about the climate,
and the questions that scientists ask today will keep them busy for many years to come.
The history of science shows that each answer opens the door to new questions, and that the
people who ask them are often the ones who change the way we see the world around us.
"""


def clean(text: str) -> str:
    """Chỉ giữ chữ cái, viết hoa."""
    return "".join(ch for ch in text.upper() if ch in ALPHABET)


def counts(text: str) -> list[int]:
    c = [0] * 26
    for ch in text:
        c[ALPHABET.index(ch)] += 1
    return c


def chi_squared(text: str) -> float:
    """Thống kê khi bình phương so tần suất chữ cái của text với tiếng Anh (nhỏ = giống tiếng Anh)."""
    n = len(text)
    c = counts(text)
    return sum((c[i] - n * ENGLISH_FREQ[ALPHABET[i]] / 100) ** 2 / (n * ENGLISH_FREQ[ALPHABET[i]] / 100) for i in range(26))


def index_of_coincidence(text: str) -> float:
    """IC = sum f_i (f_i - 1) / (n (n - 1)): xác suất hai chữ chọn ngẫu nhiên trùng nhau."""
    n = len(text)
    return sum(f * (f - 1) for f in counts(text)) / (n * (n - 1))


IC_ENGLISH = sum((p / 100) ** 2 for p in ENGLISH_FREQ.values())  # khoảng 0,0655
IC_RANDOM = 1 / 26                                                # khoảng 0,0385


def bigram_logprob(train: str = TRAIN_TEXT + SAMPLE_TEXT[:0]) -> list[list[float]]:
    """log xác suất có điều kiện P(b | a) lấy từ đoạn huấn luyện, làm trơn cộng 1."""
    t = clean(train)
    table = [[1.0] * 26 for _ in range(26)]
    for a, b in zip(t, t[1:]):
        table[ALPHABET.index(a)][ALPHABET.index(b)] += 1
    return [[math.log(x / sum(row)) for x in row] for row in table]
