#!/usr/bin/env python3
"""assets/app/core.js에서 푸터 허브 링크를 제거한다 (일회성 변환)."""
from pathlib import Path

path = Path("assets/app/core.js")
text = path.read_text(encoding="utf-8")
original = text

# 현재 main에서 확인한 정확한 앵커. 각 1건씩만 있어야 한다.
anchors = [
    ('    hub: "https://pyw31337.github.io/lets/",\n', ""),
    ('<a href="${FAMILY.hub}">렛츠 허브로 돌아가기</a> · ', ""),
    ("렛츠허브(관제 대시보드)가", "관제 대시보드가"),
]
for old, new in anchors:
    count = text.count(old)
    assert count == 1, f"앵커 개수 불일치 ({count}건): {old!r}"
    text = text.replace(old, new)

# 관리자 링크와 통합 로그인 SDK 로드는 그대로 보존한다.
assert '<a href="${BASE}admin/" data-admin-link>관리자</a>' in text, "관리자 링크가 사라졌다"
assert (
    '    s.src = "https://pyw31337.github.io/lets/sdk/lets-auth.js?v=sso2";'
    ' s.setAttribute("data-lets-auth", ""); s.defer = true;'
) in text, "SDK 로드가 사라졌다"
assert 'showcase: "https://pyw31337.github.io/all/",' in text, "FAMILY.showcase가 사라졌다"
assert 'people: "https://pyw31337.github.io/people/",' in text, "FAMILY.people이 사라졌다"

# 허브 문구 잔재 0건.
for term in ("허브", "FAMILY.hub", 'hub: "', 'pyw31337.github.io/lets/"'):
    assert text.count(term) == 0, f"허브 문구 잔재: {term!r}"

assert text != original, "변환 결과가 원본과 같다"
path.write_text(text, encoding="utf-8")
print("푸터 허브 링크 제거 완료: assets/app/core.js")
