import streamlit as st
import pandas as pd

# =========================
# 기본 설정
# =========================
st.set_page_config(
    page_title="데이트 코스 추천 테스트",
    page_icon="💗",
    layout="centered"
)

# =========================
# 첫 화면
# =========================
st.title("💗 데이트 코스 추천 테스트 💗")
st.write("오늘의 체력, 분위기, 장소, 예산에 따라 어울리는 데이트 코스를 추천해드립니다.")

st.info("학번: 2025404015 / 이름: 이수빈")

# =========================
# 캐싱 기능: CSV 데이터 불러오기
# =========================
@st.cache_data
def load_date_results():
    df = pd.read_csv("date_results.csv")
    return df

# =========================
# 로그인 상태 초기화
# =========================
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# =========================
# 로그인 기능
# =========================
st.subheader("로그인")

if not st.session_state["logged_in"]:
    user_id = st.text_input("아이디를 입력하세요")
    user_pw = st.text_input("비밀번호를 입력하세요", type="password")

    if st.button("로그인"):
        if user_id == "student" and user_pw == "1234":
            st.session_state["logged_in"] = True
            st.success("로그인 성공! 테스트를 시작할 수 있습니다.")
            st.rerun()
        else:
            st.error("아이디 또는 비밀번호가 올바르지 않습니다.")

else:
    st.success("로그인된 상태입니다.")

    if st.button("로그아웃"):
        st.session_state["logged_in"] = False
        st.rerun()

    # =========================
    # 퀴즈 시작
    # =========================
    st.subheader("데이트 코스 추천 퀴즈")

    q1 = st.radio(
        "Q1. 오늘 체력 상태는 어떤가요?",
        ["편하게 쉬고 싶어요", "적당히 이동하며 활동하고 싶어요"]
    )

    q2 = st.radio(
        "Q2. 오늘 원하는 데이트 분위기는?",
        ["편안", "감성/특별"]
    )

    q3 = st.radio(
        "Q3. 실내/실외 중 어떤 쪽이 좋나요?",
        ["실내", "실외"]
    )

    q4 = st.radio(
        "Q4. 데이트 예산은 어느 정도인가요?",
        ["가성비로 즐기고 싶어요", "조금 더 투자해서 특별하게 즐기고 싶어요"]
    )

    # 선택지를 코드 숫자로 변환
    q1_code = "1" if q1 == "편하게 쉬고 싶어요" else "2"
    q2_code = "1" if q2 == "편안" else "2"
    q3_code = "1" if q3 == "실내" else "2"
    q4_code = "1" if q4 == "가성비로 즐기고 싶어요" else "2"

    result_code = f"{q1_code}-{q2_code}-{q3_code}-{q4_code}"

    # =========================
    # 결과 출력
    # =========================
    if st.button("결과 보기"):
        df = load_date_results()

        result = df[df["code"] == result_code]

        if not result.empty:
            result_row = result.iloc[0]

            st.subheader("💌 오늘의 데이트 추천 결과")

            st.write(
                f"**당신의 선택 : [오늘 체력은 {q1}], [{q2}]한 분위기에서 [{q3}] 데이트가 좋아요, 예산은 [{q4}]**"
            )

            st.markdown("---")

            st.markdown(f"### {result_row['date_name']}")
            st.write("추천 코스")
            st.success(result_row["course"])

            st.caption(f"선택 조합 코드: {result_code}")
                # =========================
                #전체 결과표 보기
                #=========================
            st.markdown("---")
            with st.expander("전체 16가지 결과 보기"):
                df = load_date_results()
                st.dataframe(df)
            

        else:
            st.error("해당 조합의 결과를 찾을 수 없습니다. CSV 파일을 확인해주세요.")