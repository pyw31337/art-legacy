"""한국 화가 이름 통일 — 출처마다 '김홍도', '傳김홍도', '단원 김홍도' 로 달리 적어 작가 페이지가 둘로 갈라지는 것을 막는다."""
import re

# 기본 이름 → (화면에 쓸 이름, 영어 이름). 흔한 이름과 겹치는 것(이정·전기 등)은 넣지 않는다.
CANON = {
    "김홍도": ("단원 김홍도", "Kim Hong-do"), "신윤복": ("혜원 신윤복", "Shin Yun-bok"), "정선": ("겸재 정선", "Jeong Seon"),
    "김정희": ("추사 김정희", "Kim Jeong-hui"), "장승업": ("오원 장승업", "Jang Seung-eop"), "김득신": ("긍재 김득신", "Kim Deuk-sin"),
    "심사정": ("현재 심사정", "Sim Sa-jeong"), "강세황": ("표암 강세황", "Kang Se-hwang"), "윤두서": ("공재 윤두서", "Yun Du-seo"),
    "조희룡": ("조희룡", "Jo Hui-ryong"), "김명국": ("김명국", "Kim Myeong-guk"), "허련": ("소치 허련", "Heo Ryeon"),
    "안견": ("안견", "An Gyeon"), "이인문": ("이인문", "Yi In-mun"),
}
_HONOR = {v[0]: k for k, v in CANON.items()}


def _base(artist):
    s = re.sub(r"[一-鿿]+", "", artist or "")      # 한자(傳·鄭敾) 제거
    return re.sub(r"\([^)]*\)", "", s).strip()           # 괄호 덧말


def canon(artist: str):
    """작가 칸 문자열 → (한글 이름, 영어 이름) 또는 None.
    '전(傳) 김홍도'는 '전해지는' 작품이라 확정 작품과 섞지 않고, 표기만 '전 김홍도' 하나로 모은다."""
    if re.match(r"\s*(傳|전\s)", artist or ""):
        b = re.sub(r"^\s*(傳|전\s)\s*", "", _base(re.sub(r"^\s*傳", "", artist)) or "").strip()
        b = _HONOR.get(b, b)
        if b in CANON:
            return ("전 " + b, "Attributed to " + CANON[b][1])
        return None
    s = _base(artist)
    if s in CANON:
        return CANON[s]
    if s in _HONOR:
        return CANON[_HONOR[s]]
    return None
