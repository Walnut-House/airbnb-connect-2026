"""Airbnb Connect 2026 — 발표 슬라이드 정리본 (Tesseract source generator)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsk import *

A = os.path.join(ROOT, "assets")
SLIDES = []
def slide(fn):
    SLIDES.append(fn); return fn

DARK = "#26232E"; DARKCARD = "#363241"; PINK = "#FF5A7E"

def card(s, x, y, w, h, fill=BG, stroke=LINE, r=24):
    s.rect(x, y, w, h, fill, r=r, stroke=stroke, sw=2)

# ---------------------------------------------------------------- 00 cover
@slide
def s00():
    s = Slide("00-cover")
    s.rect(0, 0, 14, H, RAUSCH)
    s.text(1080, 96, 720, "2026", 300, "X", "#FCE4EC", align="right", lead=300)
    s.text(120, 150, 900, "AIRBNB CONNECT 2026 · 2026.12.03", 26, "S", RAUSCH, track=40)
    s.text(120, 210, 1500, "에어비앤비 커넥트 2026\n발표 정리본", 84, "X", INK, lead=108)
    s.text(120, 450, 1680, "2027년을 준비하는 호스트를 위한 시장 데이터와 실행 팁 — 발표 화면 19장의 내용을 빠짐없이 옮겨 다시 정리했어요.", 28, "R", SUB, lead=42)
    chapters = [("01", "2027년 큰 행사"), ("02–06", "방한 외국인 시장과 지역"),
                ("07–08", "외국인 게스트의 소비·체류"), ("09", "국내 여행 흐름"),
                ("10–11", "2027 전망과 준비할 것"), ("12", "2027년 1~4월 공휴일"),
                ("13–14", "한국 여행객과 세대별 동기"), ("15–16", "우수 게스트 할인·오늘의 세 가지"),
                ("17", "호스트 커뮤니티"), ("18–19", "Luxe 숙소의 조건")]
    s.rect(120, 590, 1680, 2, LINE)
    for i, (n, t) in enumerate(chapters):
        col, row = i % 2, i // 2
        x = 120 + col * 860; y = 620 + row * 64
        s.text(x, y, 120, n, 26, "B", RAUSCH)
        s.text(x + 130, y, 700, t, 28, "S", INK)
    s.text(120, 1012, 1600, "원본: 2026년 12월 3일 행사 현장에서 촬영한 발표 화면 사진 20장 (같은 화면 2장 포함) · 제목은 정리본에서 붙인 것", 22, "R", MUTE)
    return s

# ---------------------------------------------------------------- 01 events
@slide
def s01():
    s = Slide("01-events")
    s.header("큰 행사가 이어지면서, 호스트분들께도 새로운 기회가 열립니다.", "2027년 큰 행사", 1)
    s.rect(120, 338, 1680, 4, RAUSCH)
    xs = [120, 550, 980, 1410]; cw = 390
    months = [("2027년 8월", (xs[0] + xs[1] + cw) / 2), ("2027년 11월", xs[2] + cw / 2), ("2027년 12월", xs[3] + cw / 2)]
    for m, cx in months:
        s.text(cx - 150, 272, 300, m, 28, "B", INK, align="center")
        s.rect(cx - 14, 326, 28, 28, RAUSCH, r=14, stroke="#FFFFFF", sw=5)
    events = [("충청 유니버시아드 대회", "", "ev1.jpg"),
              ("가톨릭 서울 세계 청년대회", "", "ev2.jpg"),
              ("리그 오브 레전드 결승전", "", "ev3.jpg"),
              ("K-컬처 메가 페스티벌\n(Fan + Phenomenon)", "", "ev4.jpg")]
    for x, (t, d, img) in zip(xs, events):
        s.text(x, 392, cw, t, 28, "B", INK, lead=38)
        s.image(x, 480, cw, 420, os.path.join(A, img), r=22, fit="contain" if img == "ev2.jpg" else "cover")
        if d: s.text(x, 834, cw, d, 22, "R", SUB, lead=32)
    s.source("사진: 행사 현장에서 촬영한 발표 화면에서 잘라 옮김")
    return s

# ---------------------------------------------------------------- 02 country
@slide
def s02():
    s = Slide("02-country")
    s.header("중국이 가장 많고, 대만이 가장 빨리 늘었어요", "방한객 국가별 · 2026년 1~9월", 2)
    rows = [("중국", 547, "+29.2%", "가장 많음"), ("일본", 312, "+16.9%", None), ("대만", 186, "+32.4%", "가장 빨리 늘었음"),
            ("미주", 162, "+12%", None), ("유럽", 119, "+20%", None)]
    s.text(120, 290, 300, "2026년 1~9월", 24, "S", MUTE)
    s.text(330, 290, 400, "방한객", 24, "S", MUTE)
    s.text(1500, 290, 300, "전년 대비", 24, "S", MUTE, align="right")
    s.rect(120, 334, 1680, 2, LINE)
    for i, (c, v, g, tag) in enumerate(rows):
        y = 356 + i * 112
        if tag: s.rect(100, y - 6, 1720, 100, TINT, r=16)
        s.text(130, y + 22, 200, c, 36, "B", INK)
        bw = round(v / 547 * 860)
        s.rect(330, y + 22, bw, 46, RAUSCH if tag else "#D9D3DA", r=8)
        s.text(330 + bw + 20, y + 24, 300, f"{v}만 명", 34, "B", INK)
        s.text(1500, y + 22, 300, g, 38, "X", RAUSCH if tag == "가장 빨리 늘었음" else DEEP, align="right")
        if tag: s.text(1250, y + 34, 240, tag, 22, "S", RAUSCH, align="right")
    s.source("출처: 문화체육관광부 9월 방한 관광 동향 · 한국문화관광연구원 국제관광시장 전망 6월호 (2026)")
    return s

# ---------------------------------------------------------------- 03 outside seoul
@slide
def s03():
    s = Slide("03-outside-seoul")
    s.header("올해, 서울 밖으로 가는 외국인이 더 빨리 늘었어요", "지역 분산", 3)
    s.text(120, 282, 700, "항공 입국 외국인 중 지방공항 비중 (상반기)", 24, "S", SUB)
    base = 836
    for i, (yr, v) in enumerate([("2024년", 16.6), ("2025년", 17.8), ("2026년", 20.7)]):
        x = 150 + i * 210; h = round(v / 20.7 * 400)
        s.rect(x, base - h, 150, h, RAUSCH if i == 2 else "#CFC6CF", r=12)
        s.text(x - 20, base - h - 56, 190, f"{v}%", 40, "X", RAUSCH if i == 2 else INK, align="center")
        s.text(x - 20, base + 16, 190, yr, 26, "S", SUB, align="center")
    s.rect(130, base, 600, 3, "#BDB4BD")
    # table
    tx = 900
    s.text(tx, 282, 400, "2026년 외국인 방문객", 24, "S", SUB)
    s.text(tx + 470, 282, 200, "전년 대비", 24, "S", SUB, align="right")
    s.text(tx + 680, 282, 220, "기간", 24, "S", SUB, align="right")
    rows = [("부산", "+47.0%", "1~9월"), ("경북", "+26.4%", "2026년 발표"), ("전국 평균", "+21.5%", "1~9월"),
            ("경주", "+19.6%", "1~9월"), ("제주", "+14.7%", "11월 7일까지")]
    for i, (r_, g, p) in enumerate(rows):
        y = 330 + i * 66
        if r_ == "전국 평균": s.rect(tx - 16, y - 4, 932, 60, "#F3E4EA", r=10)
        s.text(tx, y + 8, 300, r_, 30, "B", INK)
        s.text(tx + 370, y + 6, 300, g, 32, "X", INK if r_ == "전국 평균" else RAUSCH, align="right")
        s.text(tx + 600, y + 12, 300, p, 24, "R", SUB, align="right")
    s.rect(tx, 668, 900, 2, LINE)
    for i, (big, l1) in enumerate([("34.5%", "서울 밖 지역 방문율\n(1분기, 전년 31.3%)"), ("+36.2%", "외국인 지역 체류 일수\n(1분기, 528만 일)")]):
        x = tx + i * 460
        card(s, x, 694, 440, 220)
        s.text(x + 32, 716, 400, big, 52, "X", RAUSCH)
        s.text(x + 32, 798, 400, l1, 24, "R", INK, lead=34)
    s.source("출처: 문화체육관광부 방한 관광 동향·1분기 지역관광 지표 · 한국경제(지방공항 비중) · 부산시 · 경주시 · 경북매일 · 제주도관광협회 (2026)")
    return s

# ---------------------------------------------------------------- 04 busan jeju
@slide
def s04():
    s = Slide("04-busan-jeju")
    s.header("부산·제주로 바로 오는 게스트가 늘고 있어요", "지역 직항 수요", 4)
    cards = [("324만 명", "김해·제주·청주·대구 등\n지방공항 입국 (1~9월)", "전년 대비 +37.4% ·\n전체 입국의 19.0%"),
             ("393만 명", "부산 방문 외국인 (1~9월)", "전년 대비 +47.0% ·\n9개월 만에 작년 연간 실적 돌파"),
             ("1조 162억", "부산 외국인 카드 소비\n(1~9월)", "서울 외 도시 중 유일하게\n1조 원 돌파"),
             ("228만 명", "제주 방문 외국인\n(11월 7일 기준)", "전년 대비 +14.7% ·\n이미 작년 연간(224만 명) 돌파 ·\n중국 68%, 대만 2위")]
    for i, (big, lab, det) in enumerate(cards):
        x = 120 + i * 430
        card(s, x, 280, 400, 360)
        s.text(x + 32, 310, 360, big, 54, "X", RAUSCH)
        s.text(x + 32, 396, 350, lab, 27, "S", INK, lead=38)
        s.text(x + 32, 500, 350, det, 23, "R", SUB, lead=34)
    s.rect(120, 690, 1680, 170, "#FBE3EA", r=24, stroke="#F2C3D1")
    s.text(160, 722, 1600, "하지만 소비는 아직 쏠려 있어요", 32, "B", INK)
    s.text(160, 782, 1600, "외국인 소비의 96.2%가 수도권(서울·인천·경기)과 부산·제주에서 발생했어요.", 28, "R", INK)
    s.source("출처: 문화체육관광부 · 부산시 · 한국관광데이터랩 · 한국문화관광연구원 외래관광객조사 (2026)")
    return s

# ---------------------------------------------------------------- 05 routes
@slide
def s05():
    s = Slide("05-routes")
    s.header("지방공항 하늘길이 넓어지고 있어요", "항공 노선", 5)
    stats = [("주 3,206편", "이번 겨울 지방공항 국제선\n(지난 여름보다 +11.6%)"),
             ("주 5,353회", "전체 국제선 정기편 (지난 겨울보다 +7.6%)\n일본 +314회 · 중국 +232회"),
             ("30편", "김해공항 시간당 최대 운항\n(27편에서 확대)")]
    for i, (big, d) in enumerate(stats):
        y = 276 + i * 216
        card(s, 120, y, 680, 196)
        s.text(152, y + 22, 620, big, 50, "X", RAUSCH)
        s.text(152, y + 98, 620, d, 24, "R", INK, lead=34)
    tx = 880
    s.text(tx, 282, 150, "공항", 24, "S", SUB)
    s.text(tx + 190, 282, 700, "새로 생긴 하늘길 (2026년)", 24, "S", SUB)
    s.rect(tx, 322, 920, 2, LINE)
    rows = [("김해\n(부산)", "광저우·샤먼 신규 · 12월부터 하네다 부정기(매일) ·\n쿠알라룸푸르 재개(주 8편) · 타이중(3월)", 84),
            ("청주", "샤먼 신규로 일본 중심 노선 다변화 · 시간당 슬롯 8 → 10편", 84),
            ("제주", "스좌장 신규 · 홍콩 직항(2월~)", 84),
            ("대구", "동계 국제선 14개 노선 (일본 4 · 중국 5 · 대만 · 태국 · 베트남 · 괌)", 84)]
    y = 342
    for a, t, h in rows:
        s.text(tx, y, 170, a, 28, "B", INK, lead=36)
        s.text(tx + 190, y + 2, 730, t, 25, "R", INK, lead=36)
        y += h + 22
        s.rect(tx, y - 12, 920, 1, LINE)
    s.rect(tx, 790, 920, 112, CARD, r=18)
    s.text(tx + 28, 812, 870, "반면 제주 국내선은 이번 겨울 주 118편 줄어요(여름 대비). 외국인 하늘길은 넓어지고, 내국인 하늘길은 좁아지는 셈이에요.", 24, "S", INK, lead=36)
    s.source("출처: 국토교통부 2026년 동계 정기 항공편 일정 (2026.10.25) · 한국공항공사 · 경북매일 · 서울신문 (2026)")
    return s

# ---------------------------------------------------------------- 06 regions
@slide
def s06():
    s = Slide("06-regions")
    s.header("다른 지역은요? 한 줄 인사이트", "지역별 동향", 6)
    data = [("서울", "방문 78.6%", "2026년 2분기 외국인 78.6%가 방문, 1~9월 외국인 카드 소비의 71%가 서울. 동선은 성수·남대문시장으로 확장 중."),
            ("경주", "+19.6%", "APEC 1년 효과로 1~9월 외국인 116만 명, 전년보다 +19.6%."),
            ("경북", "+26.4%", "2026년 2분기 외국인 205만 명, 전년보다 +26.4%. 국제 행사로 인지도 상승."),
            ("강원·속초", "+30%", "2분기 속초 외국인 +30%. 5개 지방공항 관광권(양양 포함)에 2027년 935억 원 편성."),
            ("대전", "", "대전을 찾는 외국인 관광객은 늘었지만, 당일치기가 많고 숙소가 부족하다는 지적이 나와요."),
            ("대구", "+12.8%", "대구공항 입국 외국인 관광 소비 +12.8%. 이번 겨울 국제선 14개 노선 운항."),
            ("청주", "8→10편", "시간당 운항 8편 → 10편, 샤먼 신규 취항. 중부권 해외 게스트의 새 관문."),
            ("전주", "+62%", "완산구(한옥마을) 관광매력도 전국 4위, 외국인 방문객 +62% (2026년 전주시 발표)."),
            ("소도시", "", "영월은 영화 촬영지로 바이럴, 반값 여행 지역(영월·거창·횡성·밀양·강진)은 온라인 언급량 증가.")]
    for i, (r_, k, body) in enumerate(data):
        col, row = i % 3, i // 3
        x = 120 + col * 573; y = 262 + row * 228
        s.rect(x, y, 533, 208, "#FBEFF3", r=22)
        s.text(x + 30, y + 24, 260, r_, 30, "B", INK)
        if k: s.text(x + 230, y + 22, 273, k, 30, "X", RAUSCH, align="right")
        s.text(x + 30, y + 80, 473, body, 22, "R", INK, lead=33)
    s.source("출처: 한국관광데이터랩 · 경주시 · 경북매일 · 인사이트 · 아시아투데이 · 뉴스1 · 국토교통부 · 한국관광공사 2027 관광 트렌드 · 문화체육관광부 (2026)")
    return s

# ---------------------------------------------------------------- 07 shopping
@slide
def s07():
    s = Slide("07-shopping")
    s.header("외국인은 무엇을, 어디서 샀을까요", "외래관광객조사 2026년 3분기 (7~9월) · 전년 같은 분기 대비", 7)
    def compare(x, y, label, now, prev, w=330):
        s.text(x, y, 330, label, 24, "S", INK)
        s.rect(x + 300, y + 2, round(now / 100 * w), 22, RAUSCH, r=6)
        s.text(x + 310 + round(now / 100 * w), y - 2, 140, f"{now}%", 24, "B", RAUSCH)
        s.rect(x + 300, y + 32, round(prev / 100 * w), 14, "#CFC6CF", r=4)
        s.text(x + 310 + round(prev / 100 * w), y + 30, 200, f"전년 {prev}%", 20, "R", SUB)
    for i, (k, big, rows, extra, foot) in enumerate([
        ("무엇을", "화장품 77%", [("향수·화장품", 77.2, 71.4)], "식료품 60.2% · 의류 52.0%", "향수·화장품은 모든 달 1위이고, 1·2·3분기 모두 전년보다 올랐어요."),
        ("어디서", "로드샵 58%", [("로드샵(거리 매장)", 57.8, 48.6), ("백화점", 28.5, 35.1)], "편의점도 25.6%예요", "1·2·3분기 모두 로드샵은 늘고 백화점은 줄었어요.")]):
        x = 120 + i * 860
        card(s, x, 270, 820, 450)
        s.text(x + 40, 298, 400, k, 26, "S", SUB)
        s.text(x + 40, 340, 740, big, 60, "X", RAUSCH)
        for j, (lab, now, prev) in enumerate(rows):
            compare(x + 40, 450 + j * 76, lab, now, prev)
        ey = 450 + len(rows) * 76 + 8
        s.text(x + 40, ey, 740, extra, 26, "S", INK)
        s.text(x + 40, ey + 56, 740, foot, 22, "R", SUB, lead=32)
    s.rect(120, 770, 1680, 150, "#F1ECF0", r=22)
    s.text(160, 794, 1600, "가장 좋았던 방문지", 26, "B", INK)
    s.text(160, 842, 1600, "명동은 1위 유지(18.9%, 1·2분기 전년보다 증가) · 성수동은 3개 분기 연속 증가(3분기 8.4%, 전년 5.0%) · 홍대는 감소(6.3%, 전년 9.2%)", 24, "R", INK)
    s.source("출처: 문화체육관광부·한국문화관광연구원 「2026 외래관광객조사 3분기 잠정치 보고서」(2026.10.30), 중복응답, 방문율·비중은 %, 증감은 %p")
    return s

# ---------------------------------------------------------------- 08 by country
@slide
def s08():
    s = Slide("08-stay-purpose")
    s.header("나라마다 머무는 기간과 방문 목적이 달라요", "외래관광객조사 2026년 3분기 · 국가별 특징", 8)
    cols = [(120, 160, "국가", "left"), (290, 180, "평균 체재", "right"), (500, 200, "다시 온 비율", "right"),
            (730, 170, "여가 목적", "right"), (960, 840, "호스트 팁", "left")]
    for x, w, t, al in cols: s.text(x, 290, w, t, 24, "S", SUB, align=al)
    s.rect(120, 334, 1680, 2, LINE)
    rows = [("중국", "5.7일", "43.7%", "81.8%", "처음 오는 분이 늘었어요. 교통·체크인 안내를 쉽게"),
            ("일본", "3.8일", "73.2%", "81.3%", "가장 짧게, 자주 와요. 셀프 체크인이 잘 맞아요"),
            ("대만", "5.1일", "48.7%", "89.4%", "여행이 목적인 분이 가장 많아요. 동네·맛집 안내"),
            ("미국", "9.1일", "42.1%", "45.1%", "사업·친지 방문이 많아 길게 머물러요. 주 단위 숙박"),
            ("홍콩", "5.3일", "69.6%", "79.5%", "다시 오는 분이 많아요. 새로운 동네를 소개")]
    for i, r_ in enumerate(rows):
        y = 352 + i * 96
        if r_[0] == "대만": s.rect(100, y - 4, 1720, 88, TINT, r=14)
        s.rect(120, y + 88, 1680, 1, LINE)
        for j, (x, w, _, al) in enumerate(cols):
            hi = (r_[0] == "미국" and j == 1) or (r_[0] == "대만" and j == 3)
            sz, wt = (30, "B") if j < 4 else (25, "R")
            s.text(x, y + 22 + (3 if j == 4 else 0), w, r_[j], sz if j else 30, "X" if hi else wt, RAUSCH if hi else INK, align=al)
    s.text(120, 850, 1680, "주요 5개국 중 미국이 가장 오래, 일본이 가장 짧게 머물러요. 전체 평균 체재는 6.2일(전년 6.6일)이에요.", 26, "S", INK)
    s.source("출처: 문화체육관광부·한국문화관광연구원 「2026 외래관광객조사 3분기 잠정치 보고서」(2026.10.30), 61일 이상 체류자 제외. 호스트 팁은 데이터에서 끌어낸 제안이에요")
    return s

# ---------------------------------------------------------------- 09 domestic
@slide
def s09():
    s = Slide("09-domestic")
    s.header("올해 국내 여행은 늘었지만, 당일치기가 더 늘었어요", "2026년 국민여행조사 2분기 잠정치 (전년 같은 분기 대비)", 9)
    stats = [("+24.7%", "국내여행 지출\n11.9조 원"), ("+15.7%", "국내여행 횟수\n8,811만 회"),
             ("+12.5%", "국내여행 일수\n1억 2,706만 일"), ("66.0%", "당일 여행 비중\n(+2.8%p)")]
    for i, (big, d) in enumerate(stats):
        x = 120 + i * 430
        hi = i == 3
        s.rect(x, 280, 400, 240, "#FBE3EA" if hi else BG, r=24, stroke="#F2C3D1" if hi else LINE, sw=2)
        s.text(x + 32, 306, 360, big, 58, "X", RAUSCH)
        s.text(x + 32, 400, 360, d, 26, "S", INK, lead=38)
    det = [("1분기에도 같았어요", "지출 +11.2%, 횟수 +16.7%. 당일 여행 비중은 63.7%로 7.2%p 올랐어요."),
           ("1박 이상 비중은 줄었어요", "1회 평균 1.45일(-2.7%), 1박 이상 비중 34.0%(-2.8%p)."),
           ("한 번에 쓰는 돈은 늘었어요", "1회 평균 지출 13.7만 원(+8.7%). 해외여행 경험률은 4.3%로 거의 그대로예요.")]
    for i, (t, d) in enumerate(det):
        x = 120 + i * 573
        card(s, x, 560, 533, 300)
        s.text(x + 36, 596, 470, t, 34, "B", INK)
        s.text(x + 36, 668, 460, d, 29, "R", INK, lead=46)
    s.source("출처: 문화체육관광부·한국문화관광연구원 「2026년 국민여행조사」 2분기 결과(잠정치, 2026.9.29), 만 15세 이상 국민. 1박 이상 비중은 당일을 뺀 값")
    return s

# ---------------------------------------------------------------- 10 2027 outlook
@slide
def s10():
    s = Slide("10-outlook-2027")
    s.header("2027년, 이런 변화가 예상돼요", "2027 전망", 10)
    s.rect(120, 262, 220, 46, RAUSCH, r=23); s.text(120, 270, 220, "숫자로 본 2027", 22, "B", "#FFFFFF", align="center")
    s.rect(980, 262, 270, 46, RAUSCH, r=23); s.text(980, 270, 270, "전문가가 본 여행 트렌드", 22, "B", "#FFFFFF", align="center")
    nums = [("2,600만 명", "한국관광공사 2027년 방한객 목표 (2028년 3,000만 명)"),
            ("1.756조 원", "2027년 관광 예산, 올해보다 19% 증가 · 김해·대구·청주·무안·양양 공항 중심 지역 관광 거점 5곳"),
            ("2027~2029", "정부가 추진하는 3년간의 ‘한국방문의 해’")]
    for i, (b, d) in enumerate(nums):
        y = 330 + i * 196
        card(s, 120, y, 820, 176)
        s.text(152, y + 20, 760, b, 46, "X", RAUSCH)
        s.text(152, y + 90, 760, d, 24, "R", INK, lead=34)
    trends = [("K-Lifestyle", "명소보다 한국인의 일상을 체험하려는 외국인 게스트"),
              ("로컬 딥다이브", "골목·시장·소도시처럼 지역 그 자체가 목적지"),
              ("짧게 자주, 1박 여행", "한국인 대다수 1박 여행 계획 · 부산은 2027년 주목할 여행지")]
    for i, (b, d) in enumerate(trends):
        y = 330 + i * 196
        s.rect(980, y, 820, 176, "#F6C9D8", r=24)
        s.text(1014, y + 26, 760, b, 44, "B", INK)
        s.text(1014, y + 98, 760, d, 25, "R", INK, lead=34)
    s.source("출처: 한국관광공사 2027 관광 트렌드 F.R.A.M.I.N.G. · 헤럴드경제 · 코리아타임스 · MTN · 익스피디아 그룹 Unpack ’27 (2026)")
    return s

# ---------------------------------------------------------------- 11 prepare (dark)
@slide
def s11():
    s = Slide("11-prepare", bg=DARK)
    s.header("내년을 준비하는 호스트를 위한 세 가지", "준비할 것", None, dark=True)
    items = [("01", "해외 게스트 맞이", "중화권·일본·대만 게스트가 계속 늘어요. 다국어 안내와 체크인 정보를 준비해 두세요."),
             ("02", "짧은 여행 대비", "주말 1~2박 수요를 놓치지 않도록 달력과 최소 숙박을 점검하세요."),
             ("03", "동네를 상품으로", "게스트는 우리 동네의 일상을 원해요. 단골 가게, 시장, 산책길을 숙소 안내에 담아 보세요.")]
    for i, (n, t, d) in enumerate(items):
        x = 120 + i * 573
        s.rect(x, 300, 533, 560, DARKCARD, r=28, stroke="#4A4558", sw=2)
        s.text(x + 44, 336, 300, n, 96, "X", PINK)
        s.text(x + 44, 494, 460, t, 42, "B", "#FFFFFF")
        s.text(x + 44, 580, 445, d, 32, "R", "#E4E1EA", lead=50)
    s.text(1600, 1012, 200, "11", 22, "S", "#8E8A9C", align="right")
    s.text(120, 1012, 900, "Airbnb Connect 2026 · 정리본", 22, "R", "#8E8A9C")
    return s

# ---------------------------------------------------------------- 12 calendar
COUNTRIES = [("한국", "#1E5BB8"), ("미국", "#2B2B2B"), ("중국", "#E0144C"), ("일본", "#F2A20C"), ("대만", "#1F9A5B"), ("홍콩", "#12B5C9")]
CC = dict(COUNTRIES)
HOL = {
    1: {1: "한미중일대홍", 2: "중", 3: "중", 11: "일", 18: "미"},
    2: {4: "대", 5: "중대", 6: "한중대홍", 7: "한중대", 8: "한중대홍", 9: "한중대홍", 10: "중대", 11: "중일", 12: "중", 13: "중",
        15: "미", 23: "일", 28: "대"},
    3: {1: "한대", 21: "일", 22: "일", 26: "홍", 27: "홍", 29: "홍"},
    4: {3: "중", 4: "중대", 5: "중대홍", 6: "대", 29: "일", 30: "대"},
}
ABBR = {"한": "한국", "미": "미국", "중": "중국", "일": "일본", "대": "대만", "홍": "홍콩"}

@slide
def s12():
    import calendar
    s = Slide("12-holidays")
    s.header("2027년 1~4월: 2월 초 설 연휴에 네 나라가 함께 쉽니다", "2027년 1~4월 공휴일", None)
    s.text(120, 218, 760, "분홍 칸은 한 나라 이상이 공휴일인 날입니다", 22, "R", SUB)
    lx = 640
    for name, col in COUNTRIES:
        s.rect(lx, 218, 24, 24, col, r=12); s.text(lx, 222, 24, name[0], 14, "B", "#FFFFFF", align="center", lead=17); s.text(lx + 32, 215, 90, name, 22, "S", INK); lx += 134
    MW = 800; CW = MW / 7; RH = 48
    months = [(1, 120, 260), (2, 1000, 260), (3, 120, 640), (4, 1000, 640)]
    for m, x0, y0 in months:
        s.text(x0, y0, 200, f"{m}월", 28, "B", INK)
        s.rect(x0, y0 + 40, MW, 3, INK)
        for k, wd in enumerate("일월화수목금토"):
            s.text(x0 + k * CW + 10, y0 + 48, 60, wd, 17, "S", RAUSCH if k == 0 else SUB)
        cal = calendar.Calendar(firstweekday=6).monthdayscalendar(2027, m)
        for r_, week in enumerate(cal):
            yy = y0 + 76 + r_ * RH
            s.rect(x0, yy + RH - 1, MW, 1, LINE)
            for k, d in enumerate(week):
                if not d: continue
                xx = x0 + k * CW
                hs = HOL[m].get(d, "")
                if hs: s.rect(xx + 2, yy + 2, CW - 4, RH - 3, "#FCE1EA", r=6)
                s.text(xx + 10, yy + 1, 60, str(d), 17, "B" if hs else "R", RAUSCH if k == 0 else INK)
                for j, c in enumerate(hs):
                    s.rect(xx + 5 + j * 18, yy + 24, 20, 20, CC[ABBR[c]], r=10, stroke="#FFFFFF", sw=1.5)
                    s.text(xx + 5 + j * 18, yy + 26, 20, c, 13, "B", "#FFFFFF", align="center", lead=16)
    s.text(120, 1012, 1500, "Airbnb Connect 2026 · 정리본", 22, "R", MUTE)
    s.text(120, 968, 1600, "※ 발표 화면의 국기를 나라 글자 표시로 바꿔 옮겼어요", 20, "R", MUTE)
    s.text(1600, 1012, 200, "12", 22, "S", MUTE, align="right")
    return s

# ---------------------------------------------------------------- 13 GWI
@slide
def s13():
    s = Slide("13-korean-travelers")
    s.header("한국 여행객은 먹거리, 볼거리, 그리고 ‘힐링’을 원합니다", "한국 여행객 vs 글로벌", 13)
    tables = [("선호하는 여행 활동", [("식도락 및 맛집 탐방", 64, 47), ("관광 및 명소 방문", 58, 50), ("쇼핑", 50, 45),
                                    ("도보 여행 및 등산", 32, 38), ("미술관 및 박물관 관람", 31, 33)]),
              ("여행 결정 영향 요인", [("편안한 ‘힐링’ 경험", 36, 25), ("현지 음식 및 음료", 31, 19), ("날씨 및 시기", 25, 23),
                                    ("이동 거리", 25, 13), ("가성비 (비용 대비 가치)", 22, 30)])]
    for i, (t, rows) in enumerate(tables):
        x = 120 + i * 860
        card(s, x, 270, 820, 620)
        s.text(x + 40, 300, 460, t, 32, "B", RAUSCH)
        s.text(x + 520, 306, 120, "한국", 22, "S", SUB, align="right")
        s.text(x + 660, 306, 120, "글로벌", 22, "S", SUB, align="right")
        for j, (lab, k, g) in enumerate(rows):
            y = 380 + j * 98
            d = k - g
            col = GREEN if d >= 5 else (RAUSCH if d <= -5 else INK)
            s.text(x + 40, y + 24, 480, lab, 28, "R", INK)
            s.text(x + 520, y + 20, 120, f"{k}%", 34, "X", col, align="right")
            s.text(x + 660, y + 20, 120, f"{g}%", 34, "B", INK, align="right")
            if j < 4: s.rect(x + 40, y + 92, 740, 1, LINE)
    s.rect(120, 912, 16, 16, GREEN, r=3)
    s.text(146, 906, 760, "한국과 글로벌 간 +5%p 이상의 차이 발생 시 항목 표시 (한국 우세)", 20, "R", SUB)
    s.rect(980, 912, 16, 16, RAUSCH, r=3)
    s.text(1006, 906, 790, "한국과 글로벌 간 -5%p 이하의 차이 발생 시 항목 표시 (한국 열세)", 20, "R", SUB)
    s.text(120, 950, 1600, "출처: GWI, 2025년 2분기~2026년 1분기 데이터", 21, "R", MUTE)
    return s

# ---------------------------------------------------------------- 14 generations
@slide
def s14():
    s = Slide("14-generations")
    s.header("세대별 여행 스타일 및 핵심 동기", "한국 여행객", 14)
    gens = [("Z세대", RAUSCH, "자유롭게, 추억을 남기는 여행", "친구들과 시간을 보내며\n오래 남을 추억 만들기",
             ["성수기를 피해 저렴한 시기에 여행합니다", "혼자만의 자유, 또는 친구들과의 추억", "모험과 새로운 경험을 우선", "사람 많고 활기찬 곳 모색"]),
            ("밀레니얼·X세대", "#24515C", "취향이 분명한, 계획된 여행", "편안하게 쉬면서\n나만의 경험을 하기",
             ["한적한 시기를 골라 여행", "취향과 필요 조건이 명확", "휴식과 문화, 액티비티의 균형", "전통적이고 진짜다운 로컬을 선호"]),
            ("가족", "#5FA8CF", "일정이 정해진 가족 여행", "온 가족이 함께\n좋은 시간을 보내기",
             ["학교 방학에 맞춰 성수기에 여행", "가족만의 방식과 분명한 필요 조건", "부모의 휴식과 아이의 놀거리를 함께", "아이와 갈 곳이 가까운 목적지"])]
    for i, (g, col, sub, mot, feats) in enumerate(gens):
        x = 120 + i * 573
        card(s, x, 262, 533, 620, fill="#FBFAFC")
        pw = 60 + len(g) * 26
        s.rect(x + 36, 290, pw, 48, col, r=24)
        s.text(x + 36, 298, pw, g, 24, "B", "#FFFFFF", align="center")
        s.text(x + 36, 360, 470, sub, 28, "B", INK)
        s.text(x + 36, 420, 300, "핵심 동기", 20, "S", MUTE)
        s.text(x + 36, 450, 470, mot, 27, "B", RAUSCH, lead=38)
        s.text(x + 36, 560, 300, "특징", 20, "S", MUTE)
        for j, f in enumerate(feats):
            y = 600 + j * 62
            s.rect(x + 40, y + 13, 8, 8, INK, r=4)
            s.text(x + 64, y, 430, f, 24, "R", INK, lead=34)
    s.text(120, 950, 1600, "출처: 에어비앤비 내부 자료, 2026년 한국 시장 스냅샷", 21, "R", MUTE)
    return s

# ---------------------------------------------------------------- 15 TRGD (dark)
@slide
def s15():
    s = Slide("15-trgd", bg=DARK)
    s.header("우수 게스트에게만 15%, 공실을 채우는 방법", "우수 평점 게스트 할인 (TRGD)", None, dark=True)
    info = [("누구에게", "후기 3개 이상, 평점 4.8 이상인\n게스트에게만 보여요"),
            ("얼마나", "15% 고정이고, 호스트가 부담해요.\n스마트 요금과 함께 쓸 수 있어요"),
            ("내가 정하는 것", "언제든 켜고 끄고, 제외일을 연 30일까지\n지정할 수 있어요")]
    for i, (t, d) in enumerate(info):
        x = 120 + i * 573
        s.rect(x, 268, 533, 190, DARKCARD, r=22, stroke="#4A4558", sw=2)
        s.text(x + 32, 292, 460, t, 30, "B", "#FFFFFF")
        s.text(x + 32, 348, 480, d, 25, "R", "#E4E1EA", lead=38)
    stats = [("~19%", "평균 수입"), ("~24%", "평균 예약 숙박일"), ("~43%", "평점 우수 게스트 예약 가능성 증가")]
    for i, (b, d) in enumerate(stats):
        x = 120 + i * 573
        s.text(x + 26, 500, 540, b, 110, "X", PINK)
        s.text(x + 32, 652, 540, d, 28, "S", "#FFFFFF")
    s.rect(120, 730, 1680, 96, "#F4EEF3", r=48)
    s.text(170, 758, 1600, "→  앱에서 켜 보고, 제외일(설 연휴와 성수기)부터 정하세요.", 32, "B", DEEP)
    s.text(120, 870, 1680, "*2026년 7월 31일~8월 30일, 우수 게스트 할인을 적용한 전 세계 숙소와 적용하지 않은 비슷한 숙소를 비교한 결과로, 숙소와 지역에 따라 다를 수 있어요.", 22, "R", "#B5B1C2", lead=32)
    s.text(1600, 1012, 200, "15", 22, "S", "#8E8A9C", align="right")
    s.text(120, 1012, 900, "Airbnb Connect 2026 · 정리본", 22, "R", "#8E8A9C")
    return s

# ---------------------------------------------------------------- 16 three things
@slide
def s16():
    s = Slide("16-three-things")
    s.header("이 세 가지 기억해주세요", "오늘", 16)
    items = [("1", "달력을 6월 말까지 열기", "해외 게스트는 1월에 봄 여행을 예약해요. 3~4월 요금부터 확인하세요."),
             ("2", "최소 숙박일 점검", "국내 게스트는 1~2박, 해외 게스트는 3~5박이에요. 둘 다에게 맞는지 보세요."),
             ("3", "우수 게스트 할인 켜기", "평일과 비수기에만 열고, 설 연휴와 성수기는 제외일로 지키세요.")]
    for i, (n, t, d) in enumerate(items):
        x = 120 + i * 573
        card(s, x, 290, 533, 450)
        s.text(x + 44, 320, 200, n, 96, "X", RAUSCH)
        s.text(x + 44, 470, 460, t, 36, "B", INK)
        s.text(x + 44, 540, 450, d, 28, "R", INK, lead=44)
    s.rect(120, 790, 1680, 110, "#F1ECF0", r=22)
    s.text(160, 824, 1600, "세 가지 모두 앱에서 5분이면 돼요. 달력은 6월 말까지 (1월 예약의 12.9%는 5~6월 체크인이에요).", 27, "S", INK)
    return s

# ---------------------------------------------------------------- 17 community
@slide
def s17():
    s = Slide("17-community")
    s.header("한국 커뮤니티 & 오픈채팅 기반 지역 커뮤니티", "커뮤니티", 17)
    s.rect(120, 250, 720, 690, "#EFEFEF", r=32)
    s.image(186, 280, 300, 588, os.path.join(A, "ph1.jpg"), r=36, name="한국 호스트 클럽 화면")
    s.image(500, 280, 286, 588, os.path.join(A, "ph2.jpg"), r=36, name="오픈채팅 화면")
    s.text(160, 888, 640, "발표 화면의 앱 캡처 (현장 사진에서 잘라 옮김)", 20, "R", MUTE)
    s.text(900, 254, 900, "아래 내용은 발표 화면 속 앱 캡처에서 읽어 옮긴 거예요", 22, "S", MUTE)
    blocks = [("한국 호스트 클럽", "커뮤니티 센터 (enter.airbnb.co.kr)",
               "회원 1.9천명 · 숙소\n탭: 대화 · 밋업 · 회원 · 자료 · 소개 · 지도\n최근 신규 회원 51명이 클럽에 가입"),
              ("서울/경기 에어비앤비 호스트 커뮤니티", "오픈채팅 (친목/모임 · 그룹채팅)",
               "참여자 592/1500 · 개설일 2023.2.22\n에어비앤비 코리아 안내: 링크(폼) 작성하여 에어비앤비\n호스트 인증 → 참여코드 메일로 안내")]
    for i, (t_, sub, d) in enumerate(blocks):
        y = 310 + i * 320
        card(s, 900, y, 900, 290)
        s.text(936, y + 30, 840, t_, 32, "B", INK)
        s.text(936, y + 84, 840, sub, 23, "S", RAUSCH)
        s.text(936, y + 132, 840, d, 24, "R", INK, lead=38)
    return s

# ---------------------------------------------------------------- 18 luxe
@slide
def s18():
    s = Slide("18-luxe")
    s.header("어떤 숙소가 Luxe가 될 수 있을까요?", "WHAT MAKES A HOME LUXE?", 18)
    s.text(120, 220, 1200, "럭셔리는 디테일에서 완성됩니다.", 30, "R", SUB)
    items = [("lx1.jpg", "Purposeful Spaces", "공간의 명확한 목적과 기능"),
             ("lx2.jpg", "Design Cohesiveness", "일관된 디자인과 완성도"),
             ("lx3.jpg", "Comfort & Functionality", "수용 인원에 맞는 침실과\n욕실, 편의시설"),
             ("lx4.jpg", "Destination-worthy\nExperience", "머무는 것 자체가\n특별한 경험")]
    for i, (img, en, ko) in enumerate(items):
        x = 120 + i * 427
        s.image(x, 300, 398, 270, os.path.join(A, img), r=22)
        n = s.text(x, 596, 398, en, 29, "B", INK, lead=38)
        s.text(x, 596 + n * 38 + 14, 398, ko, 25, "R", SUB, lead=36)
    s.rect(120, 840, 1680, 2, LINE)
    s.text(120, 868, 1680, "높은 가격이 반드시 럭셔리를 의미하지는 않습니다.", 34, "B", INK)
    s.source("발표: 에어비앤비 숙박전략팀")
    return s

# ---------------------------------------------------------------- 19 regional luxe
@slide
def s19():
    s = Slide("19-luxe-regional")
    s.header("럭셔리의 모습은 지역마다 다릅니다.", "REDEFINING LUXURY IN KOREA", 19)
    items = [("rg1.jpg", "Seoul · Urban Luxury", "세계적인 5성급 호텔과 경쟁할 수 있는 공간과 경험"),
             ("rg2.jpg", "Regional · Local Luxury", "지역의 자연, 문화, 건축적 특색을 담은 차별화된 경험")]
    for i, (img, en, ko) in enumerate(items):
        x = 120 + i * 860
        s.image(x, 330, 400, 300, os.path.join(A, img), r=20)
        s.text(x + 436, 350, 384, en, 32, "B", INK, lead=42)
        s.text(x + 436, 450, 384, ko, 26, "R", SUB, lead=38)
    s.rect(120, 720, 1680, 2, LINE)
    s.text(120, 764, 1680, "Different destinations. Different expressions of luxury.", 34, "B", INK)
    s.text(120, 824, 1680, "지역은 달라도 경험의 완성도는 타협하지 않습니다.", 28, "R", SUB)
    s.source("발표: 에어비앤비 숙박전략팀 · ※ 한국어 설명 문구는 흐린 현장 사진에서 판독해 옮긴 것이에요")
    return s

if __name__ == "__main__":
    only = sys.argv[1:]
    for fn in SLIDES:
        sl = fn()
        if only and not any(sl.name.startswith(o) for o in only): continue
        print(build(sl, os.path.join(ROOT, "src")))
