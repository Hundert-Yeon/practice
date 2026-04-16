import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import random

# ── 페이지 설정 ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI 지역분석시스템 기획서 | 영업기획팀",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── 전역 CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap');

html, body, [class*="css"] { font-family: 'Noto Sans KR', sans-serif; }

/* 사이드바 */
[data-testid="stSidebar"] { background: #0f2d52 !important; }
[data-testid="stSidebar"] * { color: rgba(255,255,255,0.85) !important; }
[data-testid="stSidebar"] .stRadio label { color: rgba(255,255,255,0.7) !important; font-size: 13px; }
[data-testid="stSidebar"] .stRadio [data-checked="true"] label { color: #6ab4ff !important; font-weight: 600; }
[data-testid="stSidebarContent"] hr { border-color: rgba(255,255,255,0.1) !important; }

/* 메트릭 카드 */
[data-testid="metric-container"] {
    background: #f0f6ff;
    border: 1px solid #dde5f0;
    border-radius: 10px;
    padding: 14px 16px;
}
[data-testid="metric-container"] [data-testid="stMetricLabel"] { font-size: 12px; color: #64748b; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { font-size: 22px; font-weight: 700; color: #0f2d52; }
[data-testid="metric-container"] [data-testid="stMetricDelta"] { font-size: 12px; }

/* 헤더 배너 */
.cover-banner {
    background: linear-gradient(135deg, #0f2d52 0%, #1a4a8a 100%);
    border-radius: 14px;
    padding: 36px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.cover-banner h1 { font-size: 32px; font-weight: 700; color: #ffffff; margin: 0 0 8px; }
.cover-banner p  { font-size: 15px; color: rgba(255,255,255,0.6); margin: 0 0 24px; }
.cover-meta { display: flex; gap: 32px; flex-wrap: wrap; }
.cover-meta-item .lbl { font-size: 10px; color: rgba(255,255,255,0.4); text-transform: uppercase; letter-spacing: .08em; }
.cover-meta-item .val { font-size: 14px; color: rgba(255,255,255,0.9); font-weight: 500; }

/* 섹션 헤더 */
.sec-header { margin-bottom: 18px; }
.sec-num  { font-size: 11px; font-weight: 700; color: #2e7dd4; letter-spacing: .1em; text-transform: uppercase; margin-bottom: 4px; }
.sec-title { font-size: 24px; font-weight: 700; color: #0f2d52; margin: 0 0 6px; }
.sec-line  { width: 36px; height: 3px; background: #2e7dd4; border-radius: 2px; margin-bottom: 20px; }

/* 카드 */
.card { background: #fff; border: 1px solid #dde5f0; border-radius: 12px; padding: 20px; margin-bottom: 12px; }
.card-blue  { border-left: 4px solid #2e7dd4; background: #f4f8fe; }
.card-green { border-left: 4px solid #1b6e3a; background: #f0faf5; }
.card-amber { border-left: 4px solid #c47a00; background: #fffbf0; }
.card-red   { border-left: 4px solid #9b1c1c; background: #fff5f5; }

/* 플로우 */
.flow-wrap { display: flex; gap: 0; margin: 20px 0; }
.flow-step { flex: 1; padding: 18px 14px; position: relative; border: 1px solid #dde5f0; }
.flow-step:first-child  { border-radius: 10px 0 0 10px; background: #f0f7ff; }
.flow-step:nth-child(2) { background: #f0faf5; border-left: none; }
.flow-step:nth-child(3) { background: #fffbf0; border-left: none; }
.flow-step:last-child   { border-radius: 0 10px 10px 0; background: #f5f0ff; border-left: none; }
.flow-step .fs-tag   { font-size: 10px; font-weight: 700; color: #2e7dd4; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 6px; }
.flow-step .fs-title { font-size: 15px; font-weight: 700; color: #0f2d52; margin-bottom: 5px; }
.flow-step .fs-desc  { font-size: 12px; color: #64748b; line-height: 1.5; }
.flow-arrow { display: flex; align-items: center; padding: 0 4px; font-size: 18px; color: #2e7dd4; }

/* 태그 */
.tag { display: inline-block; font-size: 11px; font-weight: 500; padding: 3px 9px; border-radius: 20px; margin: 2px; }
.t-blue   { background: #e8f2fd; color: #1a56a0; }
.t-green  { background: #e6f4ec; color: #1b6e3a; }
.t-amber  { background: #fff4e0; color: #7c4a00; }
.t-red    { background: #fdecea; color: #9b1c1c; }
.t-purple { background: #f3edfe; color: #5b21b6; }

/* 순위 행 */
.rank-row { display: flex; align-items: center; gap: 8px; padding: 6px 0; border-bottom: 1px solid #f0f4f8; }
.rank-row:last-child { border: none; }
.rk { font-size: 11px; font-weight: 700; color: #cbd5e1; width: 18px; text-align: center; }
.rn { font-size: 13px; color: #1a2332; flex: 1; }
.rb { font-size: 10px; padding: 2px 7px; border-radius: 20px; font-weight: 600; }
.rb-hot { background: #fff4e0; color: #c45900; }
.rb-new { background: #fdecea; color: #9b1c1c; }
.rb-up  { background: #e6f4ec; color: #1b6e3a; }
.rb-ss  { background: #e8f2fd; color: #1a56a0; }

/* 행정동 버튼 그리드 */
.dong-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-top: 12px; }
.dong-btn { border: 1px solid #dde5f0; border-radius: 8px; padding: 10px; cursor: pointer; background: #fff; text-align: left; }
.dong-btn.hot  { border-color: #e08020; background: #fff8ed; }
.dong-btn.rise { border-color: #1b6e3a; background: #e6f4ec; }
.dong-btn .dn2 { font-size: 12px; font-weight: 600; color: #0f2d52; }
.dong-btn .dp  { font-size: 10px; color: #94a3b8; margin-top: 2px; }
.dong-btn .dbadge { font-size: 10px; padding: 1px 6px; border-radius: 20px; margin-top: 4px; font-weight: 600; display: inline-block; }
.dbadge-hot { background: #fff4e0; color: #c45900; }
.dbadge-up  { background: #e6f4ec; color: #1b6e3a; }

/* 인사이트 */
.insight-row { display: flex; gap: 12px; align-items: flex-start; padding: 10px 0; border-bottom: 1px solid #f0f4f8; }
.insight-row:last-child { border: none; }
.insight-icon { width: 28px; height: 28px; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; flex-shrink: 0; }
.ic-blue  { background: #e8f2fd; color: #1a56a0; }
.ic-green { background: #e6f4ec; color: #1b6e3a; }
.ic-amber { background: #fff4e0; color: #c45900; }
.ic-red   { background: #fdecea; color: #9b1c1c; }
.insight-head { font-size: 13px; font-weight: 600; color: #0f2d52; margin-bottom: 3px; }
.insight-desc { font-size: 12px; color: #64748b; line-height: 1.5; }

/* 강조 박스 */
.highlight { background: #e8f2fd; border-left: 4px solid #2e7dd4; border-radius: 0 8px 8px 0; padding: 12px 16px; font-size: 13px; color: #1a56a0; margin: 16px 0; font-style: italic; }

/* 마일스톤 */
.ms-card { border-radius: 10px; border: 1px solid #dde5f0; padding: 18px; background: #fff; height: 100%; }
.ms-week { font-size: 11px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; margin-bottom: 6px; }
.ms-title { font-size: 15px; font-weight: 700; color: #0f2d52; margin-bottom: 10px; }

/* 대시보드 상단바 */
.db-topbar { background: #0f2d52; border-radius: 10px 10px 0 0; padding: 12px 18px; display: flex; align-items: center; justify-content: space-between; }
.db-topbar-title { font-size: 14px; font-weight: 600; color: #fff; }
.db-topbar-upd { font-size: 11px; color: rgba(255,255,255,0.45); background: rgba(255,255,255,0.07); padding: 3px 10px; border-radius: 20px; }
.db-wrap { border: 1px solid #dde5f0; border-radius: 10px; overflow: hidden; }
.db-body { padding: 16px 18px; background: #fff; }

/* 브레드크럼 */
.breadcrumb { font-size: 12px; color: #94a3b8; margin-bottom: 8px; }
.bc-link { color: #2e7dd4; font-weight: 500; cursor: pointer; text-decoration: underline; }
.bc-sep { color: #dde5f0; margin: 0 4px; }
.bc-cur { color: #0f2d52; font-weight: 600; }

/* 레벨 바 */
.level-bar { display: flex; gap: 6px; align-items: center; margin-bottom: 14px; flex-wrap: wrap; }
.lv { font-size: 11px; font-weight: 600; padding: 4px 12px; border-radius: 20px; }
.lv-active { background: #e8f2fd; color: #1a56a0; }
.lv-done   { background: #e6f4ec; color: #1b6e3a; }
.lv-next   { background: #f0f0f4; color: #aaa; }
.lv-sep    { color: #dde5f0; font-size: 12px; }

/* 시·도 버튼 */
.sido-btn { border: 1px solid #dde5f0; border-radius: 8px; padding: 12px; cursor: pointer; background: #fff; text-align: left; width: 100%; }
.sido-btn.active { border-color: #1a56a0; background: #0f2d52; }
.sido-btn .sbn { font-size: 13px; font-weight: 600; }
.sido-btn .sbp { font-size: 11px; color: #94a3b8; }
.sido-btn .sbt { font-size: 11px; margin-top: 4px; }
.sido-btn.active .sbn, .sido-btn.active .sbp, .sido-btn.active .sbt { color: rgba(255,255,255,0.85); }

/* KPI 테이블 */
.kpi-table { width: 100%; border-collapse: collapse; border-radius: 10px; overflow: hidden; border: 1px solid #dde5f0; }
.kpi-table th { background: #0f2d52; color: #fff; font-size: 12px; font-weight: 600; padding: 12px 14px; text-align: left; }
.kpi-table td { padding: 11px 14px; font-size: 13px; border-bottom: 1px solid #f0f4f8; }
.kpi-table tr:nth-child(even) td { background: #f7f9fc; }
.kpi-table tr:last-child td { border-bottom: none; }
.kpi-num { font-weight: 700; color: #1b6e3a; }
.kpi-lbl { font-weight: 600; color: #0f2d52; }

/* 리스크 */
.risk-num { font-size: 38px; font-weight: 700; color: #e2e8f0; line-height: 1; margin-bottom: 8px; }
.risk-title { font-size: 14px; font-weight: 700; color: #0f2d52; margin-bottom: 8px; }
.risk-tag { font-size: 11px; padding: 3px 8px; border-radius: 4px; background: #fdecea; color: #9b1c1c; display: inline-block; margin-bottom: 10px; }
.risk-desc { font-size: 12px; color: #64748b; line-height: 1.6; }

/* 연령 바 */
.age-col { text-align: center; }
.age-lbl { font-size: 11px; color: #94a3b8; margin-top: 4px; }
.age-val { font-size: 11px; font-weight: 700; color: #4a5568; margin-top: 2px; }

/* 검색 결과 */
.sr-item { border: 1px solid #dde5f0; border-radius: 8px; padding: 10px; background: #f7f9fc; cursor: pointer; }
.si-name { font-size: 12px; font-weight: 600; color: #0f2d52; }
.si-type { font-size: 10px; color: #94a3b8; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)


# ── 데이터 ────────────────────────────────────────────────────────────────────
@st.cache_data
def get_db():
    return {
        "인천": {
            "pop": "299만", "grdp": "89.2조", "retail": 112.4, "spend": "198만원",
            "popT": "+0.8%", "retailT": "+2.1%",
            "tags": [("크루즈 관광객","t-blue"),("인천공항 면세","t-blue"),("송도 팝업","t-green"),("외국인 소비↑","t-amber"),("청라 개발호재","t-amber")],
            "food": [("송도 오마카세 급부상","rb-hot"),("차이나타운 재방문↑","rb-up"),("부평 로컬카페 확산","rb-up"),("연수구 브런치 맛집↑","rb-ss")],
            "trend": [("인천 크루즈 일정","rb-hot"),("송도 신규 맛집","rb-up"),("인천 팝업스토어","rb-new")],
            "districts": {
                "연수구": {
                    "pop":"36.2만","popT":"+1.4%","retail":118.0,"spend":"212만원","retailT":"+2.8%","grdp":"18.4%",
                    "tags":[("송도 팝업","t-blue"),("국제도시 개발","t-green"),("글로벌캠퍼스","t-blue"),("고급주거 수요","t-amber")],
                    "food":[("오마카세 급부상","rb-hot"),("센트럴파크 카페↑","rb-up"),("글로벌 브런치","rb-new"),("CGV 주변 맛집","rb-ss")],
                    "trend":[("송도동 맛집","rb-hot"),("연수구 아파트","rb-up"),("국제병원","rb-ss")],
                    "dongs":[
                        {"n":"송도1동","pop":"2.8만","hot":True,"rise":False,"badge":"검색 1위","detail":True},
                        {"n":"송도2동","pop":"2.6만","hot":True,"rise":False,"badge":"소비 급등","detail":True},
                        {"n":"송도3동","pop":"2.1만","hot":False,"rise":True,"badge":"개발 활성","detail":False},
                        {"n":"연수1동","pop":"2.4만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"연수2동","pop":"2.2만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"연수3동","pop":"1.9만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"청학동","pop":"1.8만","hot":False,"rise":True,"badge":"재개발↑","detail":False},
                        {"n":"선학동","pop":"1.7만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"옥련1동","pop":"2.0만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"옥련2동","pop":"1.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"동춘1동","pop":"2.3만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"동춘2동","pop":"2.1만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"동춘3동","pop":"1.9만","hot":False,"rise":False,"badge":None,"detail":False},
                    ],
                    "dong_detail":{
                        "송도1동":{
                            "pop":"2.8만","popT":"+2.3%","spend":"241만원","retail":124.8,"foreign":"6.4%","avgAge":"36.2세",
                            "age":[18,14,34,22,12],"ageLbl":["10대이하","20대","30대","40대","50대+"],
                            "tags":[("국제업무지구","t-blue"),("외국인 거주↑","t-blue"),("오마카세 급부상","t-green"),("센트럴파크 인근","t-green"),("프리미엄 소비","t-amber")],
                            "trend":[("송도1동 오마카세","rb-hot"),("센트럴파크 카페","rb-up"),("송도 파인다이닝","rb-new"),("외국인 맛집","rb-up"),("루프탑 레스토랑","rb-new")],
                            "food":[("오마카세·일식 파인다이닝","rb-hot"),("스페셜티 커피 카페","rb-up"),("글로벌 브런치","rb-new"),("와인바·비스트로","rb-up"),("프리미엄 베이커리","rb-ss")],
                            "insights":[
                                ("ic-blue","↑","프리미엄 F&B 수요 급증","외국인 거주자 증가(+0.9%p)와 국제업무지구 직장인 유입으로 오마카세·파인다이닝 검색 전월 대비 38% 급등."),
                                ("ic-green","+","30대 핵심 소비층 집중","평균 연령 36.2세로 연수구 내 최연소 동. 30대 비중 34%로 트렌디한 라이프스타일 MD 구성 우위."),
                                ("ic-amber","!","센트럴파크 집객 효과 활용","센트럴파크 주변 카페·브런치 검색 지속 상위권. 주말 10~14시 팝업 이벤트 연계 권장."),
                                ("ic-red","↓","가성비보다 프리미엄 적합","20대 비중 14%로 낮음. 품질·경험 중심 프리미엄 포지셔닝이 이 상권에 더 적합."),
                            ],
                        },
                        "송도2동":{
                            "pop":"2.6만","popT":"+1.9%","spend":"228만원","retail":121.3,"foreign":"4.8%","avgAge":"37.8세",
                            "age":[16,15,30,26,13],"ageLbl":["10대이하","20대","30대","40대","50대+"],
                            "tags":[("주거 밀집","t-blue"),("소비 급증","t-amber"),("신규 상권 형성","t-green")],
                            "trend":[("송도2동 카페","rb-hot"),("송도2동 맛집","rb-up"),("신규 상가","rb-up")],
                            "food":[("카페형 베이커리↑","rb-hot"),("가족 레스토랑","rb-up"),("편의식 전문점","rb-ss")],
                            "insights":[
                                ("ic-blue","↑","소비 급증 중인 신흥 상권","신규 입주세대 증가로 소비지출 전년 대비 5.2% 급증. 생활밀착형 상권 육성 시점."),
                                ("ic-green","+","40대 가족 소비층 강세","40대 비중 26%로 가족 외식·교육 관련 소비 강세. 키즈 친화 MD 검토 가능."),
                            ],
                        },
                    },
                },
                "남동구": {
                    "pop":"52.1만","popT":"+0.3%","retail":110.0,"spend":"185만원","retailT":"+0.8%","grdp":"12.1%",
                    "tags":[("구월상권","t-blue"),("소래포구 관광","t-green"),("남동공단","t-amber")],
                    "food":[("소래포구 해산물↑","rb-hot"),("구월동 음식거리","rb-up"),("간석오거리 카페","rb-ss")],
                    "trend":[("구월동 쇼핑","rb-hot"),("남동공단 채용","rb-ss"),("소래포구 주차","rb-up")],
                    "dongs":[
                        {"n":"구월1동","pop":"4.1만","hot":True,"rise":False,"badge":"검색 1위","detail":False},
                        {"n":"구월2동","pop":"3.8만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"구월3동","pop":"3.2만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"간석1동","pop":"2.9만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"간석2동","pop":"2.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"만수1동","pop":"2.4만","hot":False,"rise":True,"badge":"재개발","detail":False},
                        {"n":"만수2동","pop":"2.2만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"서창동","pop":"3.1만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
                "부평구": {
                    "pop":"50.8만","popT":"-0.5%","retail":106.0,"spend":"176만원","retailT":"-0.3%","grdp":"10.8%",
                    "tags":[("부평역 상권","t-blue"),("문화특구","t-green"),("재개발 이슈","t-amber")],
                    "food":[("부평 먹자골목↑","rb-hot"),("삼산동 카페거리","rb-up"),("갈산동 브런치","rb-ss")],
                    "trend":[("부평역 맛집","rb-hot"),("부평 재개발","rb-up"),("문화특구 행사","rb-ss")],
                    "dongs":[
                        {"n":"부평1동","pop":"4.2만","hot":True,"rise":False,"badge":"검색 상위","detail":False},
                        {"n":"부평2동","pop":"3.9만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"부평3동","pop":"3.4만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"십정1동","pop":"2.8만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"산곡1동","pop":"2.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"갈산1동","pop":"2.4만","hot":False,"rise":True,"badge":"카페↑","detail":False},
                    ], "dong_detail":{},
                },
            },
        },
        "서울": {
            "pop":"941만","grdp":"480조","retail":118.7,"spend":"234만원","popT":"-0.4%","retailT":"+1.5%",
            "tags":[("성수 팝업 열풍","t-blue"),("강남 명품↑","t-amber"),("2030 소비회복","t-green"),("외국인 관광객","t-blue")],
            "food":[("성수 빈티지샵 핫플","rb-hot"),("한남동 카페거리↑","rb-up"),("강남 오마카세 대기↑","rb-hot")],
            "trend":[("성수동 팝업스토어","rb-hot"),("강남 명품 세일","rb-up"),("한남동 맛집","rb-up")],
            "districts":{
                "강남구":{
                    "pop":"55.3만","popT":"+0.2%","retail":132.0,"spend":"312만원","retailT":"+2.1%","grdp":"9.8%",
                    "tags":[("명품 소비↑","t-amber"),("청담 플래그십","t-blue"),("압구정 재개발","t-amber")],
                    "food":[("오마카세 대기↑","rb-hot"),("청담 파인다이닝","rb-up"),("압구정 카페거리","rb-ss")],
                    "trend":[("강남 명품 세일","rb-hot"),("압구정 재개발","rb-up"),("청담 레스토랑","rb-ss")],
                    "dongs":[
                        {"n":"압구정동","pop":"2.1만","hot":True,"rise":False,"badge":"명품 1위","detail":False},
                        {"n":"신사동","pop":"2.8만","hot":True,"rise":False,"badge":"팝업↑","detail":False},
                        {"n":"청담동","pop":"1.9만","hot":False,"rise":True,"badge":"플래그십","detail":False},
                        {"n":"역삼1동","pop":"4.2만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"역삼2동","pop":"3.8만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"삼성1동","pop":"3.1만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"대치1동","pop":"3.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"개포1동","pop":"2.9만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
                "성동구":{
                    "pop":"30.1만","popT":"+1.2%","retail":124.0,"spend":"245만원","retailT":"+3.4%","grdp":"4.2%",
                    "tags":[("성수 팝업 성지","t-blue"),("MZ 핫플","t-green"),("젠트리피케이션","t-amber")],
                    "food":[("성수 팝업 줄서기","rb-hot"),("뚝도시장 카페↑","rb-up"),("왕십리 먹자골목","rb-ss")],
                    "trend":[("성수동 팝업","rb-hot"),("성수 카페","rb-up"),("뚝섬역 맛집","rb-up")],
                    "dongs":[
                        {"n":"성수1가1동","pop":"1.8만","hot":True,"rise":False,"badge":"팝업 1위","detail":False},
                        {"n":"성수1가2동","pop":"1.6만","hot":True,"rise":False,"badge":"급등","detail":False},
                        {"n":"성수2가1동","pop":"2.1만","hot":False,"rise":True,"badge":"상권↑","detail":False},
                        {"n":"왕십리2동","pop":"2.8만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"행당1동","pop":"2.4만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"금호1가동","pop":"2.2만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
                "마포구":{
                    "pop":"37.8만","popT":"-0.2%","retail":119.0,"spend":"228만원","retailT":"+1.2%","grdp":"5.1%",
                    "tags":[("홍대 상권","t-blue"),("망원 로컬","t-green"),("연남 카페거리","t-green")],
                    "food":[("망원동 브런치↑","rb-hot"),("연남동 카페거리","rb-up"),("홍대 클럽거리","rb-ss")],
                    "trend":[("홍대 맛집","rb-hot"),("망원동 카페","rb-up"),("연남동 팝업","rb-new")],
                    "dongs":[
                        {"n":"서교동","pop":"2.6만","hot":True,"rise":False,"badge":"홍대 핫플","detail":False},
                        {"n":"연남동","pop":"2.2만","hot":True,"rise":False,"badge":"급상승","detail":False},
                        {"n":"망원1동","pop":"2.4만","hot":False,"rise":True,"badge":"브런치↑","detail":False},
                        {"n":"합정동","pop":"2.1만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"상암동","pop":"4.8만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"성산1동","pop":"3.2만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
            },
        },
        "부산": {
            "pop":"332만","grdp":"98.5조","retail":108.3,"spend":"186만원","popT":"-0.6%","retailT":"-0.8%",
            "tags":[("해운대 관광시즌","t-blue"),("북항 재개발","t-amber"),("서면 상권 회복","t-green")],
            "food":[("해운대 씨푸드↑","rb-hot"),("서면 로컬카페↑","rb-up"),("광안리 루프탑 바","rb-new")],
            "trend":[("부산 해수욕장","rb-hot"),("해운대 맛집","rb-up"),("북항 개발","rb-ss")],
            "districts":{
                "해운대구":{
                    "pop":"41.8만","popT":"-0.3%","retail":114.0,"spend":"198만원","retailT":"+0.8%","grdp":"8.4%",
                    "tags":[("해변 관광","t-blue"),("마린시티 부촌","t-amber"),("센텀 쇼핑","t-blue")],
                    "food":[("해수욕장 씨푸드↑","rb-hot"),("센텀 레스토랑","rb-up"),("마린시티 와인바","rb-new")],
                    "trend":[("해운대 해수욕장","rb-hot"),("센텀시티 쇼핑","rb-up"),("마린시티 맛집","rb-ss")],
                    "dongs":[
                        {"n":"우1동","pop":"3.8만","hot":True,"rise":False,"badge":"관광 1위","detail":False},
                        {"n":"중1동","pop":"3.2만","hot":True,"rise":False,"badge":"소비↑","detail":False},
                        {"n":"재송1동","pop":"4.1만","hot":False,"rise":True,"badge":"개발↑","detail":False},
                        {"n":"반여1동","pop":"2.9만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"좌1동","pop":"3.4만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"송정동","pop":"1.8만","hot":False,"rise":True,"badge":"서핑↑","detail":False},
                    ], "dong_detail":{},
                },
                "부산진구":{
                    "pop":"37.1만","popT":"-0.7%","retail":109.0,"spend":"182만원","retailT":"-0.2%","grdp":"6.2%",
                    "tags":[("서면 중심상권","t-blue"),("전포카페거리","t-green"),("부전시장","t-amber")],
                    "food":[("서면 먹자골목↑","rb-hot"),("전포카페거리 MZ↑","rb-hot"),("부전시장 먹거리","rb-ss")],
                    "trend":[("서면 맛집","rb-hot"),("전포 카페","rb-up"),("부산진 쇼핑","rb-ss")],
                    "dongs":[
                        {"n":"부전1동","pop":"3.6만","hot":True,"rise":False,"badge":"검색 1위","detail":False},
                        {"n":"전포1동","pop":"2.4만","hot":True,"rise":False,"badge":"MZ 급등","detail":False},
                        {"n":"전포2동","pop":"2.2만","hot":False,"rise":True,"badge":"카페↑","detail":False},
                        {"n":"개금1동","pop":"3.1만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"당감1동","pop":"2.8만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
            },
        },
        "대구": {
            "pop":"236만","grdp":"56.2조","retail":104.1,"spend":"172만원","popT":"-0.9%","retailT":"+0.5%",
            "tags":[("동성로 상권 부활","t-blue"),("섬유산업 침체","t-red"),("청년 창업↑","t-green")],
            "food":[("동성로 MZ 맛집↑","rb-hot"),("수성못 카페투어↑","rb-up"),("서문시장 먹거리","rb-ss")],
            "trend":[("동성로 팝업","rb-hot"),("수성못 카페","rb-up"),("청년 창업","rb-new")],
            "districts":{
                "수성구":{
                    "pop":"43.2만","popT":"-0.4%","retail":112.0,"spend":"224만원","retailT":"+1.4%","grdp":"7.8%",
                    "tags":[("수성못 관광","t-green"),("학군 수요↑","t-blue"),("범어 부촌","t-amber")],
                    "food":[("수성못 카페투어↑","rb-hot"),("범어동 파인다이닝","rb-up"),("황금동 음식거리","rb-ss")],
                    "trend":[("수성못 카페","rb-hot"),("범어동 맛집","rb-up"),("수성구 학원","rb-ss")],
                    "dongs":[
                        {"n":"수성1가동","pop":"2.4만","hot":True,"rise":False,"badge":"카페 1위","detail":False},
                        {"n":"황금1동","pop":"3.8만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"범어1동","pop":"3.2만","hot":True,"rise":False,"badge":"파인다이닝","detail":False},
                        {"n":"만촌1동","pop":"3.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"지산1동","pop":"2.8만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
                "중구":{
                    "pop":"7.8만","popT":"-1.2%","retail":116.0,"spend":"208만원","retailT":"+0.9%","grdp":"3.1%",
                    "tags":[("동성로 핵심","t-blue"),("근대골목 관광","t-green"),("이월드 인근","t-blue")],
                    "food":[("동성로 팝업↑","rb-hot"),("서문시장 야시장","rb-up"),("근대골목 카페","rb-ss")],
                    "trend":[("동성로 맛집","rb-hot"),("서문시장 야시장","rb-up"),("근대골목 투어","rb-ss")],
                    "dongs":[
                        {"n":"성내1동","pop":"1.2만","hot":True,"rise":False,"badge":"팝업 1위","detail":False},
                        {"n":"동인1가동","pop":"0.8만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"남산1동","pop":"1.4만","hot":False,"rise":True,"badge":"트렌드↑","detail":False},
                        {"n":"대봉1동","pop":"1.6만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
            },
        },
        "광주": {
            "pop":"143만","grdp":"38.7조","retail":106.8,"spend":"168만원","popT":"-0.3%","retailT":"+1.2%",
            "tags":[("비엔날레 시즌","t-blue"),("친환경 소비↑","t-green"),("문화예술 행사","t-amber")],
            "food":[("양림동 역사카페↑","rb-hot"),("충장로 로컬맛집","rb-up"),("상무지구 브런치↑","rb-up")],
            "trend":[("광주 비엔날레","rb-hot"),("양림동 카페거리","rb-up"),("상무지구 맛집","rb-up")],
            "districts":{
                "서구":{
                    "pop":"28.4만","popT":"-0.5%","retail":108.0,"spend":"172만원","retailT":"+0.6%","grdp":"6.2%",
                    "tags":[("상무지구 중심","t-blue"),("치평동 상권","t-green"),("금호지구","t-blue")],
                    "food":[("상무지구 브런치↑","rb-hot"),("치평동 카페거리","rb-up"),("금호동 맛집","rb-ss")],
                    "trend":[("상무지구 맛집","rb-hot"),("치평 카페","rb-up"),("서구 아파트","rb-ss")],
                    "dongs":[
                        {"n":"치평동","pop":"4.2만","hot":True,"rise":False,"badge":"브런치 1위","detail":False},
                        {"n":"상무1동","pop":"3.8만","hot":False,"rise":True,"badge":"소비↑","detail":False},
                        {"n":"화정1동","pop":"3.4만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"풍암동","pop":"3.6만","hot":False,"rise":False,"badge":None,"detail":False},
                        {"n":"농성1동","pop":"2.4만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
                "동구":{
                    "pop":"9.5만","popT":"-1.1%","retail":112.0,"spend":"188만원","retailT":"+1.8%","grdp":"2.8%",
                    "tags":[("충장로 문화거리","t-blue"),("양림동 역사마을","t-green"),("5·18 성지","t-blue")],
                    "food":[("양림동 카페↑","rb-hot"),("충장로 맛집","rb-up"),("동명동 감성카페","rb-new")],
                    "trend":[("양림동 카페","rb-hot"),("충장로 쇼핑","rb-up"),("동구 문화행사","rb-ss")],
                    "dongs":[
                        {"n":"양림동","pop":"0.9만","hot":True,"rise":False,"badge":"역사카페 1위","detail":False},
                        {"n":"충장1동","pop":"1.8만","hot":True,"rise":False,"badge":"검색↑","detail":False},
                        {"n":"계림1동","pop":"1.4만","hot":False,"rise":True,"badge":"상권↑","detail":False},
                        {"n":"산수1동","pop":"1.6만","hot":False,"rise":False,"badge":None,"detail":False},
                    ], "dong_detail":{},
                },
            },
        },
    }


DB = get_db()

# ── 헬퍼 함수 ─────────────────────────────────────────────────────────────────
def render_tags(tag_list):
    html = '<div style="display:flex;flex-wrap:wrap;gap:4px;margin:8px 0">'
    for t, cls in tag_list:
        html += f'<span class="tag {cls}">{t}</span>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def render_rank_list(items, title):
    html = f'<div style="font-size:11px;font-weight:600;color:#64748b;margin-bottom:8px">{title}</div>'
    for t, cls in items:
        lbl = {"rb-hot":"급등","rb-new":"신규","rb-up":"상승","rb-ss":"유지"}.get(cls,"")
        html += f'<div class="rank-row"><span class="rk">·</span><span class="rn">{t}</span><span class="rb {cls}">{lbl}</span></div>'
    st.markdown(f'<div class="mini" style="padding:12px">{html}</div>', unsafe_allow_html=True)

def metric_cards(d, cols=4):
    up_dn = lambda v: "normal" if v.startswith("+") else "inverse"
    cols_st = st.columns(cols)
    with cols_st[0]: st.metric("인구수", d["pop"], d["popT"])
    with cols_st[1]: st.metric("소매판매지수", f"{d['retail']}", d.get("retailT","—"))
    with cols_st[2]: st.metric("1인당 소비지출", d["spend"])
    with cols_st[3]: st.metric("GRDP / 기여도", d.get("grdp","—"))

def retail_trend_chart(base_val, label):
    months = ["10월","11월","12월","1월","2월","3월","4월"]
    seed = int(base_val * 100)
    rng = random.Random(seed)
    vals = [round(base_val - 4 + i * 0.9 + (rng.random() - 0.5) * 0.8, 1) for i in range(7)]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=vals, mode="lines+markers",
        line=dict(color="#378ADD", width=2),
        marker=dict(size=6, color="#378ADD"),
        fill="tozeroy", fillcolor="rgba(55,138,221,0.07)",
        name="소매판매지수"
    ))
    fig.update_layout(
        height=180, margin=dict(l=10, r=10, t=10, b=30),
        plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, tickfont=dict(size=11)),
        yaxis=dict(gridcolor="rgba(0,0,0,0.05)", tickfont=dict(size=10)),
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

def age_bar_chart(age_vals, age_lbls):
    colors = ["#B5D4F4","#85B7EB","#378ADD","#185FA5","#0C447C"]
    fig = go.Figure()
    for i, (v, lbl) in enumerate(zip(age_vals, age_lbls)):
        fig.add_trace(go.Bar(x=[lbl], y=[v], marker_color=colors[i], name=lbl, showlegend=False))
    fig.update_layout(
        height=160, margin=dict(l=0, r=0, t=0, b=30),
        plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
        bargap=0.3,
        xaxis=dict(showgrid=False, tickfont=dict(size=11)),
        yaxis=dict(gridcolor="rgba(0,0,0,0.05)", tickfont=dict(size=10), ticksuffix="%"),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

def sido_retail_chart(sido_name):
    gd = DB[sido_name]["districts"]
    gu_names = list(gd.keys())
    retail_vals = [gd[g]["retail"] for g in gu_names]
    fig = go.Figure(go.Bar(
        x=gu_names, y=retail_vals,
        marker_color=["#378ADD" if v == max(retail_vals) else "#B5D4F4" for v in retail_vals],
        text=[str(v) for v in retail_vals], textposition="outside",
    ))
    fig.update_layout(
        height=200, margin=dict(l=0, r=0, t=10, b=30),
        plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, tickfont=dict(size=11)),
        yaxis=dict(gridcolor="rgba(0,0,0,0.04)", tickfont=dict(size=10), range=[90, max(retail_vals)+10]),
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


# ── 사이드바 ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:16px 0 12px">
      <div style="font-size:18px;font-weight:700;color:#fff;margin-bottom:4px">📊 AI 지역분석</div>
      <div style="font-size:11px;color:rgba(255,255,255,0.4)">영업기획팀 · 2026.04</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    page = st.radio("", [
        "📋  기획서 전문",
        "01  요약",
        "02  현황 및 문제 정의",
        "03  AI 솔루션 설계",
        "04  기대 효과 / KPI",
        "05  리스크 및 대응",
        "06  실행 계획",
        "🗺  대시보드 — 라이브 데모",
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown('<div style="font-size:11px;color:rgba(255,255,255,0.3);padding-bottom:8px">수치는 추정치이며<br>도입 전 검증이 필요합니다</div>', unsafe_allow_html=True)


# ── 페이지 분기 ───────────────────────────────────────────────────────────────

# ════════════════════════════════════════════════════════════════════════════
# 기획서 전문
# ════════════════════════════════════════════════════════════════════════════
if "기획서 전문" in page:
    st.markdown("""
    <div class="cover-banner">
      <h1>AI 지역 거시환경 자동 분석 시스템 구축</h1>
      <p>Regional Intelligence Dashboard — 영업기획팀 효율화 프로젝트</p>
      <div class="cover-meta">
        <div class="cover-meta-item"><span class="lbl">제안팀</span><div class="val">영업기획팀</div></div>
        <div class="cover-meta-item"><span class="lbl">대상</span><div class="val">9명 전체 구성원</div></div>
        <div class="cover-meta-item"><span class="lbl">기간</span><div class="val">총 8주 (4단계)</div></div>
        <div class="cover-meta-item"><span class="lbl">작성일</span><div class="val">2026. 04</div></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.info("📋 좌측 사이드바에서 각 섹션(01~06) 또는 대시보드를 선택하면 해당 내용을 확인할 수 있습니다.")
    c1,c2,c3 = st.columns(3)
    with c1:
        st.markdown("""<div class="card card-blue"><b>01 요약</b><br><small>문제 / 솔루션 / 기대효과</small></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card card-red" style="margin-top:10px"><b>04 KPI</b><br><small>5가지 정량 목표</small></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="card card-blue"><b>02 현황</b><br><small>문제 정의 및 수치 근거</small></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card card-red" style="margin-top:10px"><b>05 리스크</b><br><small>3가지 리스크 및 대응</small></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="card card-green"><b>03 솔루션</b><br><small>AI 설계 및 역할 분담</small></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card card-amber" style="margin-top:10px"><b>06 실행계획</b><br><small>8주 마일스톤</small></div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# 01 요약
# ════════════════════════════════════════════════════════════════════════════
if "01" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">01</div>
      <div class="sec-title">요약</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="card card-red">
          <div style="font-size:10px;font-weight:700;color:#9b1c1c;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px">문제</div>
          <div style="font-size:36px;font-weight:700;color:#9b1c1c;line-height:1;margin-bottom:10px">36h</div>
          <div style="font-size:13px;color:#1a2332;line-height:1.7">지역별 거시경제·트렌드 데이터를 <strong>1인당 주 4시간 이상</strong> 수작업 수집·분석. 팀 전체 주 36시간 낭비로 전략 기획 본연의 업무 투입 구조적 제한.</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="card card-blue">
          <div style="font-size:10px;font-weight:700;color:#1a56a0;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px">솔루션</div>
          <div style="font-size:36px;font-weight:700;color:#1a56a0;line-height:1;margin-bottom:10px">3단계</div>
          <div style="font-size:13px;color:#1a2332;line-height:1.7">AI가 통계청·검색트렌드·뉴스를 실시간 수집·분석. <strong>시·도→행정구→행정동</strong> 3단계 드릴다운 대시보드로 클릭 한 번에 인사이트 제공.</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="card card-green">
          <div style="font-size:10px;font-weight:700;color:#1b6e3a;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px">기대효과</div>
          <div style="font-size:36px;font-weight:700;color:#1b6e3a;line-height:1;margin-bottom:10px">↓90%</div>
          <div style="font-size:13px;color:#1a2332;line-height:1.7">분석 소요시간 <strong>90% 단축</strong> (4시간→24분), 데이터 정확도 향상, MD 의사결정 속도 2배 이상 향상.</div>
        </div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# 02 현황
# ════════════════════════════════════════════════════════════════════════════
if "02" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">02</div>
      <div class="sec-title">현황 및 문제 정의</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    현재 영업기획팀 9명은 매주 지역별 거시경제 분석 자료를 통계청 KOSIS, 네이버·구글 트렌드, 뉴스 검색 등 다수의 사이트에 개별 접속하여 데이터를 직접 수집하고 있다.
    이 과정에서 1인당 최소 4시간, 팀 전체로는 **주 36시간 이상**의 시간이 단순 수집 작업에 소비되어 전략 기획 본연의 업무 투입이 구조적으로 제한된다.
    """)
    st.markdown("""
    데이터 수집 방식의 파편화로 인해 담당자별 분석 기준과 수집 범위가 달라 동일 지역에 대한 해석이 팀원 간 불일치하는 사례가 발생한다.
    또한 트렌드·이슈 데이터는 실시간성이 중요함에도 수작업 특성상 **주 1~2회 업데이트**가 한계로, 시의성 있는 의사결정에 걸림돌이 된다.
    """)
    st.markdown("""
    MD 전략 수립에 필요한 정보는 거시지표를 넘어 지역별 실시간 소비 이슈, 검색 트렌드 키워드, 맛집·라이프스타일 변화까지 포함한다.
    이를 개인이 모두 탐색하는 현재 구조는 인력 효율 측면의 명백한 비효율이며 AI 자동화가 시급하다.
    """)
    st.markdown('<div class="highlight">※ 수치 근거: 팀원 인터뷰 기반 평균 소요시간 추정 (1인 4시간 × 9명). 도입 전 2주간 실제 측정으로 검증 권장.</div>', unsafe_allow_html=True)

    st.markdown("#### 주간 소요시간 비교")
    fig = go.Figure()
    categories = ["데이터 수집","분석·정리","보고서 작성"]
    before = [18, 12, 6]
    after  = [0.5, 1.5, 1.6]
    colors_b = ["#B5D4F4","#378ADD","#185FA5"]
    for i, (cat, bv, av) in enumerate(zip(categories, before, after)):
        fig.add_trace(go.Bar(name=cat+" (현재)", x=["수작업 (현재)"], y=[bv],
                             marker_color=colors_b[i], legendgroup=cat))
        fig.add_trace(go.Bar(name=cat+" (AI 도입)", x=["AI 도입 후"], y=[av],
                             marker_color=colors_b[i], opacity=0.5, legendgroup=cat, showlegend=False))
    fig.update_layout(barmode="stack", height=280, margin=dict(l=0,r=0,t=10,b=0),
                      plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
                      yaxis_title="주간 소요시간 (h)",
                      legend=dict(orientation="h", y=-0.15, font=dict(size=11)))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


# ════════════════════════════════════════════════════════════════════════════
# 03 솔루션
# ════════════════════════════════════════════════════════════════════════════
if "03" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">03</div>
      <div class="sec-title">AI 솔루션 설계</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="flow-wrap">
      <div class="flow-step"><div class="fs-tag">Problem</div><div class="fs-title">분산 데이터</div><div class="fs-desc">통계청, 검색포털, 뉴스 등 소스별 수작업 수집</div></div>
      <div class="flow-arrow">→</div>
      <div class="flow-step"><div class="fs-tag">Data</div><div class="fs-title">자동 수집</div><div class="fs-desc">API·크롤링으로 지역별 데이터 실시간 통합</div></div>
      <div class="flow-arrow">→</div>
      <div class="flow-step"><div class="fs-tag">Insight</div><div class="fs-title">AI 분석</div><div class="fs-desc">LLM이 트렌드 요약·이슈 추출·소비지표 해석</div></div>
      <div class="flow-arrow">→</div>
      <div class="flow-step"><div class="fs-tag">Action</div><div class="fs-title">MD 의사결정</div><div class="fs-desc">대시보드 클릭 → 인사이트 즉시 활용</div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 구체적인 AI 활용 방식")
    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown("""<div class="card card-blue">
        <div style="font-size:13px;font-weight:700;color:#0f2d52;margin-bottom:8px">🔗 데이터 수집 레이어</div>
        <div style="font-size:13px;color:#4a5568;line-height:1.7">통계청 KOSIS Open API, 네이버·구글 트렌드 API, 뉴스 RSS 자동 호출. 매일 새벽 스케줄러로 전국 지역별 갱신.</div>
        </div>""", unsafe_allow_html=True)
    with a2:
        st.markdown("""<div class="card card-green">
        <div style="font-size:13px;font-weight:700;color:#0f2d52;margin-bottom:8px">🤖 AI 분석 레이어</div>
        <div style="font-size:13px;color:#4a5568;line-height:1.7">LLM(Claude/GPT)이 핵심 이슈 키워드·소비 트렌드·맛집 버즈 순위를 자동 추출·요약.</div>
        </div>""", unsafe_allow_html=True)
    with a3:
        st.markdown("""<div class="card card-amber">
        <div style="font-size:13px;font-weight:700;color:#0f2d52;margin-bottom:8px">📊 시각화 레이어</div>
        <div style="font-size:13px;color:#4a5568;line-height:1.7">시·도→행정구→행정동 3단계 드릴다운. 클릭 시 인구·소비 지표 차트와 이슈 태그 즉시 렌더링.</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("#### 사람 vs AI 역할 분담")
    r1, r2 = st.columns(2)
    with r1:
        st.markdown("""<div class="card card-green">
        <div style="font-size:13px;font-weight:700;color:#1b6e3a;margin-bottom:10px">🤖 AI 담당 역할</div>
        <ul style="font-size:13px;color:#4a5568;line-height:2;padding-left:16px">
          <li>공공 API·뉴스 데이터 자동 수집 및 정제</li>
          <li>지역별 이슈 키워드 추출 및 요약</li>
          <li>소비 트렌드 변화 감지 및 알림</li>
          <li>지표 간 상관관계 1차 해석</li>
          <li>차트·표·태그 자동 생성</li>
        </ul></div>""", unsafe_allow_html=True)
    with r2:
        st.markdown("""<div class="card card-amber">
        <div style="font-size:13px;font-weight:700;color:#7c4a00;margin-bottom:10px">👤 사람 담당 역할</div>
        <ul style="font-size:13px;color:#4a5568;line-height:2;padding-left:16px">
          <li>MD 전략 방향성 및 기획 판단</li>
          <li>AI 분석 결과의 맥락적 해석</li>
          <li>이상 데이터 검증 및 보정</li>
          <li>임원 보고 자료 편집·커뮤니케이션</li>
          <li>신규 분석 어젠다 설정</li>
        </ul></div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# 04 기대효과
# ════════════════════════════════════════════════════════════════════════════
if "04" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">04</div>
      <div class="sec-title">기대 효과 — KPI 5가지</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    kpi_data = [
        ("분석 소요시간 절감","1인 주 4시간","1인 주 24분 (↓90%)","팀원 작업일지 월 측정"),
        ("팀 전체 절감 시간","주 36시간","주 3.6시간 (32.4h 절감)","시스템 접속 로그"),
        ("데이터 업데이트 주기","주 1~2회 수작업","매일 자동 갱신","스케줄러 실행 로그"),
        ("분석 커버 지역 수","2~3개 지역/담당","전국 17개 광역시도 100%","대시보드 지역 탭 수"),
        ("MD 보고서 작성 시간","보고서당 평균 3시간","보고서당 1시간 이내 (↓67%)","착수~완료 시간 측정"),
    ]
    df = pd.DataFrame(kpi_data, columns=["KPI","현재 (Before)","목표 (After)","측정 방식"])
    st.markdown("""
    <table class="kpi-table">
      <thead><tr><th>KPI</th><th>현재 (Before)</th><th>목표 (After)</th><th>측정 방식</th></tr></thead>
      <tbody>""" +
      "".join(f"<tr><td class='kpi-lbl'>{r[0]}</td><td>{r[1]}</td><td class='kpi-num'>{r[2]}</td><td style='color:#64748b;font-size:12px'>{r[3]}</td></tr>" for r in kpi_data) +
      """</tbody></table>""", unsafe_allow_html=True)

    st.markdown('<div class="highlight">※ 목표 수치는 유사 사례(유통사 데이터팀 AI 도입) 기반 추정치. 도입 후 4주 시점 중간 측정으로 재조정 권장.</div>', unsafe_allow_html=True)

    st.markdown("#### KPI 시각화")
    fig = go.Figure()
    kpi_lbls = ["분석시간\n절감", "팀 절감\n시간", "업데이트\n주기", "커버\n지역수", "보고서\n작성시간"]
    before_pct = [100, 100, 100, 100, 100]
    after_pct  = [10, 10, 14, 100, 33]
    fig.add_trace(go.Bar(name="현재", x=kpi_lbls, y=before_pct, marker_color="#dde5f0"))
    fig.add_trace(go.Bar(name="목표", x=kpi_lbls, y=after_pct,  marker_color="#378ADD"))
    fig.update_layout(barmode="group", height=260, margin=dict(l=0,r=0,t=10,b=0),
                      plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
                      yaxis_title="상대값 (%)", legend=dict(orientation="h", y=-0.2))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


# ════════════════════════════════════════════════════════════════════════════
# 05 리스크
# ════════════════════════════════════════════════════════════════════════════
if "05" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">05</div>
      <div class="sec-title">리스크 및 대응 방안</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    risks = [
        ("01","데이터 정확도·신뢰성","공공 API 오류·결측, AI 요약 오류 가능성","원본 소스 링크 동시 노출, 월 1회 샘플 검증 프로세스 수립, AI 요약에 검토 필요 플래그 기능 추가."),
        ("02","초기 구축 비용·일정","개발 인력 부재, 일정 지연, 예산 초과","무료 공공 API로 MVP 먼저 구축, 단계별 검수 계약, 8주 타임박스 내 최소 기능 우선 완성."),
        ("03","구성원 활용도 저하","새 시스템 학습 저항, 기존 습관 유지","파일럿 2명 설계 참여, 1페이지 가이드 제작, 4주 기존 방식 병행 후 전환."),
    ]
    r1, r2, r3 = st.columns(3)
    for col, (num, title, risk, action) in zip([r1, r2, r3], risks):
        with col:
            st.markdown(f"""
            <div class="card">
              <div class="risk-num">{num}</div>
              <div class="risk-title">{title}</div>
              <div class="risk-tag">{risk}</div>
              <div class="risk-desc">{action}</div>
            </div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# 06 실행계획
# ════════════════════════════════════════════════════════════════════════════
if "06" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">06</div>
      <div class="sec-title">실행 계획 — 8주 마일스톤</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("전체 프로젝트는 4단계 8주로 운영된다. 1~2주차 기반 설계에서 확정된 소스와 화면 구조를 바탕으로 3~4주차 MVP를 신속 개발하고, 5~6주차 행정동 드릴다운까지 고도화한 뒤, 7~8주차 팀 전환 및 KPI 측정을 완료한다.")

    ms = [
        ("1–2주차","기반 설계","#2e7dd4",["요구사항 정의 (팀 인터뷰)","활용 데이터 소스 확정","API 연결 가능 여부 검증","화면 와이어프레임 작성"]),
        ("3–4주차","MVP 개발","#1b6e3a",["통계청 API 자동 수집 구축","AI 키워드 추출 연동","지역 클릭 대시보드 프로토타입","2개 지역 파일럿 테스트"]),
        ("5–6주차","고도화·검증","#c47a00",["전국 17개 지역 확대","맛집·트렌드 데이터 연동","행정동 드릴다운 완성","데이터 정확도 1차 검증"]),
        ("7–8주차","운영 전환","#7c3aed",["팀 전체 사용법 교육","기존 방식 병행 후 전환","KPI 초기값 측정","개선사항 수집·반영"]),
    ]
    cols = st.columns(4)
    for col, (week, title, color, items) in zip(cols, ms):
        with col:
            items_html = "".join(f"<li style='padding:5px 0;border-bottom:1px solid #f0f4f8;font-size:12px;color:#64748b'>{it}</li>" for it in items)
            st.markdown(f"""
            <div class="card" style="border-top:3px solid {color}">
              <div style="font-size:11px;font-weight:700;color:{color};letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px">{week}</div>
              <div style="font-size:15px;font-weight:700;color:#0f2d52;margin-bottom:10px">{title}</div>
              <ul style="list-style:none;padding:0">{items_html}</ul>
            </div>""", unsafe_allow_html=True)

    st.markdown("#### 8주 타임라인")
    gantt_data = []
    tasks = [("기반 설계",1,2,"#B5D4F4"),("MVP 개발",3,4,"#378ADD"),("고도화·검증",5,6,"#EF9F27"),("운영 전환",7,8,"#9F7AEA")]
    fig = go.Figure()
    for task, s, e, color in tasks:
        fig.add_trace(go.Bar(name=task, x=[e-s+1], y=[task], base=s-1, orientation="h",
                             marker_color=color, text=f"{s}~{e}주", textposition="inside",
                             insidetextanchor="middle", textfont=dict(size=12, color="#fff")))
    fig.update_layout(barmode="overlay", height=200, margin=dict(l=0,r=0,t=10,b=0),
                      plot_bgcolor="#fafcff", paper_bgcolor="rgba(0,0,0,0)",
                      xaxis=dict(tickvals=list(range(9)), ticktext=[f"{i}주" for i in range(9)],
                                 range=[0,8.5], showgrid=True, gridcolor="rgba(0,0,0,0.05)"),
                      yaxis=dict(showgrid=False), showlegend=False)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


# ════════════════════════════════════════════════════════════════════════════
# 대시보드 — 라이브 데모
# ════════════════════════════════════════════════════════════════════════════
if "대시보드" in page:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-num">부록</div>
      <div class="sec-title">대시보드 — 라이브 데모</div>
      <div class="sec-line"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── session state 초기화
    if "sido" not in st.session_state:   st.session_state.sido = None
    if "gu"   not in st.session_state:   st.session_state.gu   = None
    if "dong" not in st.session_state:   st.session_state.dong = None
    if "search_q" not in st.session_state: st.session_state.search_q = ""

    def set_sido(n): st.session_state.sido=n; st.session_state.gu=None; st.session_state.dong=None
    def set_gu(n):   st.session_state.gu=n;   st.session_state.dong=None
    def set_dong(n): st.session_state.dong=n
    def go_sido():   st.session_state.sido=None; st.session_state.gu=None; st.session_state.dong=None
    def go_gu():     st.session_state.gu=None; st.session_state.dong=None
    def go_dong():   st.session_state.dong=None

    sido  = st.session_state.sido
    gu    = st.session_state.gu
    dong  = st.session_state.dong

    # ── 대시보드 상단바
    st.markdown("""
    <div class="db-topbar">
      <div class="db-topbar-title">🟢 지역 거시환경 AI 분석 대시보드</div>
      <div class="db-topbar-upd">기준 2026.04 · 자동 갱신</div>
    </div>
    """, unsafe_allow_html=True)

    # ── 브레드크럼
    bc = '<div class="breadcrumb">'
    bc += '<span class="bc-link" onclick="">전국</span>'
    if sido:
        bc += f'<span class="bc-sep"> › </span>'
        bc += f'<span class="{"bc-cur" if not gu else "bc-link"}">{sido}</span>'
    if gu:
        bc += f'<span class="bc-sep"> › </span>'
        bc += f'<span class="{"bc-cur" if not dong else "bc-link"}">{gu}</span>'
    if dong:
        bc += f'<span class="bc-sep"> › </span><span class="bc-cur">{dong}</span>'
    bc += '</div>'
    st.markdown(bc, unsafe_allow_html=True)

    # ── 레벨 바
    lv1 = "lv-done" if sido else "lv-active"
    lv2 = "lv-done" if gu else ("lv-active" if sido else "lv-next")
    lv3 = "lv-active" if dong else ("lv-active" if gu else "lv-next")
    st.markdown(f"""
    <div class="level-bar">
      <span class="lv {lv1}">시·도{"  ✓" if sido else ""}</span>
      <span class="lv-sep">›</span>
      <span class="lv {lv2}">행정구·군{"  ✓" if gu else ""}</span>
      <span class="lv-sep">›</span>
      <span class="lv {lv3}">행정동 상세</span>
    </div>""", unsafe_allow_html=True)

    # ── 검색
    search_q = st.text_input("🔍 지역명 검색", placeholder="연수구, 송도1동, 강남구...",
                              label_visibility="collapsed", key="search_input")

    if search_q:
        results = []
        for sn, sd in DB.items():
            if search_q in sn:
                results.append(("시·도", sn, None, None))
            for gn, gd in sd["districts"].items():
                if search_q in gn:
                    results.append(("행정구", sn, gn, None))
                for dk in gd["dongs"]:
                    if search_q in dk["n"]:
                        results.append(("행정동", sn, gn, dk["n"]))
        if results:
            st.markdown(f'<div style="font-size:12px;color:#2e7dd4;font-weight:600;margin-bottom:8px">검색 결과 {len(results)}건</div>', unsafe_allow_html=True)
            rcols = st.columns(min(len(results), 4))
            for i, (typ, sn, gn, dn) in enumerate(results[:4]):
                with rcols[i]:
                    lbl = f"{sn}{(' '+gn) if gn else ''}{(' '+dn) if dn else ''}"
                    if st.button(f"📍 {lbl}\n{typ}", key=f"sr_{i}", use_container_width=True):
                        st.session_state.sido = sn
                        if gn: st.session_state.gu = gn
                        if dn: st.session_state.dong = dn
                        st.rerun()
        else:
            st.caption("검색 결과가 없습니다.")
        st.divider()
        sido = st.session_state.sido
        gu   = st.session_state.gu
        dong = st.session_state.dong

    # ════ LEVEL 1: 시·도 선택 ════
    st.markdown('<div class="panel-label" style="font-size:12px;font-weight:700;color:#64748b;margin-bottom:8px">시·도를 선택하세요</div>', unsafe_allow_html=True)
    sido_cols = st.columns(len(DB))
    for col, (sn, sd) in zip(sido_cols, DB.items()):
        with col:
            is_active = sido == sn
            btn_style = "background:#0f2d52;color:white;border:1.5px solid #1a56a0;" if is_active else "background:#fff;color:#0f2d52;border:1px solid #dde5f0;"
            st.markdown(f"""
            <div style="{btn_style}border-radius:8px;padding:11px 8px;text-align:center;margin-bottom:4px">
              <div style="font-size:14px;font-weight:700;{'color:#fff' if is_active else 'color:#0f2d52'}">{sn}</div>
              <div style="font-size:11px;{'color:rgba(255,255,255,0.6)' if is_active else 'color:#94a3b8'};margin-top:2px">인구 {sd['pop']}</div>
              <div style="font-size:11px;color:{'#a5f3c0' if is_active else ('#2E7D32' if sd['popT'].startswith('+') else '#C62828')};margin-top:3px">{sd['popT']}</div>
            </div>""", unsafe_allow_html=True)
            if st.button("선택" if not is_active else "✓ 선택됨", key=f"sido_{sn}",
                         use_container_width=True, type="primary" if is_active else "secondary"):
                set_sido(sn); st.rerun()

    if sido:
        st.divider()
        sd = DB[sido]

        # 지표
        metric_cards({"pop":sd["pop"],"popT":sd["popT"],"retail":sd["retail"],
                      "retailT":sd["retailT"],"spend":sd["spend"],"grdp":sd.get("grdp","—")})
        render_tags(sd["tags"])

        fc1, fc2 = st.columns(2)
        with fc1: render_rank_list(sd["food"], "인기 맛집·소비 트렌드")
        with fc2: render_rank_list(sd["trend"], "급상승 검색어")

        # 행정구별 소매판매지수 차트
        st.markdown("**행정구별 소매판매지수**")
        sido_retail_chart(sido)

        st.divider()

        # ════ LEVEL 2: 행정구 선택 ════
        st.markdown('<div style="font-size:12px;font-weight:700;color:#64748b;margin-bottom:8px">행정구·군을 선택하세요</div>', unsafe_allow_html=True)
        gu_list = list(sd["districts"].keys())
        gu_cols = st.columns(len(gu_list))
        for col, gn in zip(gu_cols, gu_list):
            with col:
                gd = sd["districts"][gn]
                is_active = gu == gn
                btn_style = "background:#1a4a8a;color:white;border:1.5px solid #2e7dd4;" if is_active else "background:#f7f9fc;color:#0f2d52;border:1px solid #dde5f0;"
                st.markdown(f"""
                <div style="{btn_style}border-radius:8px;padding:10px 8px;text-align:center;margin-bottom:4px">
                  <div style="font-size:13px;font-weight:700;{'color:#fff' if is_active else 'color:#0f2d52'}">{gn}</div>
                  <div style="font-size:11px;{'color:rgba(255,255,255,0.6)' if is_active else 'color:#94a3b8'}">인구 {gd['pop']}</div>
                  <div style="font-size:11px;color:{'#a5f3c0' if is_active else ('#2E7D32' if gd['popT'].startswith('+') else '#C62828')};margin-top:2px">{gd['popT']}</div>
                </div>""", unsafe_allow_html=True)
                if st.button("선택" if not is_active else "✓", key=f"gu_{gn}",
                             use_container_width=True, type="primary" if is_active else "secondary"):
                    set_gu(gn); st.rerun()

        if gu:
            st.divider()
            gd = sd["districts"][gu]

            # 구 상세 헤더
            hc1, hc2 = st.columns([6, 1])
            with hc1:
                st.markdown(f"#### {gu} 상세 현황")
            with hc2:
                if st.button("← 뒤로", key="back_gu"): go_gu(); st.rerun()

            metric_cards({"pop":gd["pop"],"popT":gd["popT"],"retail":gd["retail"],
                          "retailT":gd["retailT"],"spend":gd["spend"],"grdp":gd.get("grdp","—")})
            render_tags(gd["tags"])

            fc1, fc2 = st.columns(2)
            with fc1: render_rank_list(gd["food"], "인기 맛집·소비 트렌드")
            with fc2: render_rank_list(gd["trend"], "급상승 검색어")

            st.markdown("**소매판매지수 추이**")
            retail_trend_chart(gd["retail"], gu)

            st.divider()

            # ════ LEVEL 3: 행정동 목록 ════
            dong_list = gd["dongs"]
            st.markdown(f'<div style="font-size:12px;font-weight:700;color:#64748b;margin-bottom:10px">행정동 목록 — {gu} ({len(dong_list)}개동) · 클릭하여 상세 분석</div>', unsafe_allow_html=True)

            n_cols = 5
            rows = [dong_list[i:i+n_cols] for i in range(0, len(dong_list), n_cols)]
            for row in rows:
                dcols = st.columns(n_cols)
                for col, dk in zip(dcols, row):
                    with col:
                        is_sel = dong == dk["n"]
                        bg = "#fff8ed" if dk["hot"] else ("#e6f4ec" if dk["rise"] else "#f7f9fc")
                        border = "#e08020" if dk["hot"] else ("#1b6e3a" if dk["rise"] else "#dde5f0")
                        if is_sel:
                            bg, border = "#e8f2fd", "#1a56a0"
                        badge_html = ""
                        if dk.get("badge"):
                            bc2 = "dbadge-hot" if dk["hot"] else "dbadge-up"
                            badge_html = f'<div class="dbadge {bc2}">{dk["badge"]}</div>'
                        st.markdown(f"""
                        <div style="background:{bg};border:1.5px solid {border};border-radius:8px;padding:9px 8px;margin-bottom:4px;text-align:center">
                          <div style="font-size:12px;font-weight:{'700' if is_sel else '600'};color:#0f2d52">{dk['n']}</div>
                          <div style="font-size:10px;color:#94a3b8;margin-top:2px">{dk['pop']}</div>
                          {badge_html}
                        </div>""", unsafe_allow_html=True)
                        if st.button("▶", key=f"dong_{dk['n']}", use_container_width=True,
                                     type="primary" if is_sel else "secondary"):
                            set_dong(dk["n"]); st.rerun()

            if dong:
                st.divider()
                dd = gd.get("dong_detail", {}).get(dong)

                dh1, dh2 = st.columns([6,1])
                with dh1: st.markdown(f"#### {dong} 상세 분석")
                with dh2:
                    if st.button("← 뒤로", key="back_dong"): go_dong(); st.rerun()

                if dd:
                    # 지표
                    c1,c2,c3,c4 = st.columns(4)
                    with c1: st.metric("총 인구", dd["pop"], dd["popT"])
                    with c2: st.metric("1인당 월 소비지출", dd["spend"])
                    with c3: st.metric("외국인 비율", dd["foreign"])
                    with c4: st.metric("소매판매지수", dd["retail"], f"연수구比 +5.4p")

                    render_tags(dd["tags"])

                    # 연령 + 소매판매 차트
                    ac1, ac2 = st.columns(2)
                    with ac1:
                        st.markdown("**연령대별 인구 분포**")
                        age_bar_chart(dd["age"], dd["ageLbl"])
                    with ac2:
                        st.markdown("**소매판매지수 추이**")
                        retail_trend_chart(dd["retail"], dong)

                    fc1, fc2 = st.columns(2)
                    with fc1: render_rank_list(dd["trend"], "급상승 검색 키워드")
                    with fc2: render_rank_list(dd["food"], "인기 맛집·소비 업종")

                    # AI 인사이트
                    st.markdown("**AI 종합 인사이트**")
                    for ic, icon, head, desc in dd["insights"]:
                        card_cls = {"ic-blue":"card-blue","ic-green":"card-green","ic-amber":"card-amber","ic-red":"card-red"}.get(ic,"card")
                        st.markdown(f"""
                        <div class="card {card_cls}" style="padding:14px">
                          <div class="insight-row">
                            <div class="insight-icon {ic}">{icon}</div>
                            <div>
                              <div class="insight-head">{head}</div>
                              <div class="insight-desc">{desc}</div>
                            </div>
                          </div>
                        </div>""", unsafe_allow_html=True)
                else:
                    dk_data = next((d for d in dong_list if d["n"] == dong), {})
                    st.metric("추정 인구", dk_data.get("pop","—"))
                    st.info("이 행정동의 상세 데이터는 실제 시스템 구축 후 통계청 KOSIS API와 연동하여 자동 수집됩니다.")

# 기획서 전문 모드에서 직접 exec 방지용 종료
