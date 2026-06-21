import streamlit as st
import pandas as pd

# =========================
# 기본 설정
# =========================
st.set_page_config(
    page_title="AMHS 효율화 설계안 비교 웹앱",
    page_icon="🏭",
    layout="wide"
)

st.title("AMHS 효율화 설계안 비교 웹앱")

st.markdown("""
### 프로젝트 목적

본 프로젝트는 실제 SK하이닉스 AMHS 시스템을 재현한 것이 아니라,  
IT(AMHS) 직무의 **기획·설계·효율화 업무를 이해하기 위한 학습용 미니 웹앱**입니다.

가상의 자동 물류 조건을 설정하고, 조건 변화에 따라 어떤 설계안이 더 효율적인지 비교합니다.

공개적으로 이해 가능한 자동 물류 개념을 바탕으로  
여러 설계안을 비교하고, 사용자가 설정한 평가 기준에 따라 적합한 설계안을 선택하는 구조입니다.
""")

st.warning("""
본 웹앱은 실제 FAB 구조, AMHS 장비 구성, MCS/MES 연동, 현업 운영 기준을 반영하지 않습니다.  
목적은 실제 시스템 구현이 아니라, 자동 물류 시스템 설계안을 기준에 따라 비교하는 사고 과정을 학습하는 것입니다.
""")

# =========================
# 설계안 설명
# =========================
st.header("1. 비교할 설계안")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("A안. 중앙 Stocker 중심 구조")
    st.write("""
    중앙 보관 지점을 중심으로 여러 공정 장비로 이송하는 구조입니다.

    **장점**
    - 구조가 단순함
    - 관리와 모니터링이 쉬움
    - 초기 구축 난이도가 낮음

    **단점**
    - 중앙 지점에 병목이 생길 수 있음
    - 생산량 증가 시 확장성이 낮을 수 있음
    """)

with col2:
    st.subheader("B안. 구역별 분산 Stocker 구조")
    st.write("""
    주요 공정 구역 근처에 보관 지점을 분산 배치하는 구조입니다.

    **장점**
    - 이송 대기 분산 가능
    - 확장성 우수
    - 특정 지점 병목 완화 가능

    **단점**
    - 설계와 운영이 복잡해짐
    - 관리 포인트가 늘어남
    """)

with col3:
    st.subheader("C안. 병목 구간 강화 구조")
    st.write("""
    이송량이 많거나 중요도가 높은 구간을 강화하는 구조입니다.

    **장점**
    - 핵심 병목 구간 대응에 유리
    - 처리 효율성을 높일 수 있음

    **단점**
    - 특정 조건에 최적화될 수 있음
    - 유연성과 확장성이 낮아질 수 있음
    - 구축 난이도가 높을 수 있음
    """)

# =========================
# 기본 점수표
# =========================
st.header("2. 설계안별 기본 평가 점수")

scores = pd.DataFrame({
    "평가 기준": ["처리 효율성", "안정성", "확장성", "운영 단순성", "구축 난이도"],
    "A안 중앙 Stocker 중심 구조": [3, 3, 2, 5, 5],
    "B안 구역별 분산 Stocker 구조": [4, 4, 5, 3, 3],
    "C안 병목 구간 강화 구조": [5, 3, 3, 3, 2]
})

st.write("""
각 설계안은 1점에서 5점 사이로 평가했습니다.  
점수는 실제 현업 기준이 아니라, 학습용 비교를 위한 가상 기준입니다.
""")

st.dataframe(scores, use_container_width=True)

# =========================
# 가상 라인 조건 입력
# =========================
st.header("3. 가상 라인 조건 설정")

st.write("""
아래 조건은 실제 FAB 데이터를 반영한 것이 아니라,  
자동 물류 설계안을 비교하기 위한 학습용 가상 조건입니다.  
조건에 따라 각 설계안의 적합성이 달라질 수 있습니다.
""")

transport_volume = st.slider(
    "이송량 수준",
    min_value=1,
    max_value=5,
    value=3,
    help="값이 높을수록 많은 이송 요청을 처리해야 하는 상황을 의미합니다."
)

line_complexity = st.slider(
    "라인 복잡도",
    min_value=1,
    max_value=5,
    value=3,
    help="값이 높을수록 공정 구역과 이동 경로가 복잡한 상황을 의미합니다."
)

future_expansion = st.slider(
    "향후 확장 가능성",
    min_value=1,
    max_value=5,
    value=3,
    help="값이 높을수록 향후 장비 추가나 생산량 증가 가능성이 큰 상황을 의미합니다."
)

bottleneck_risk = st.slider(
    "병목 우려도",
    min_value=1,
    max_value=5,
    value=3,
    help="값이 높을수록 특정 구간에 부하가 몰릴 가능성이 큰 상황을 의미합니다."
)

simplicity_need = st.slider(
    "운영 단순성 필요도",
    min_value=1,
    max_value=5,
    value=3,
    help="값이 높을수록 복잡한 구조보다 단순한 운영 구조가 필요한 상황을 의미합니다."
)

st.write("""
설정한 가상 조건은 아래 평가 점수에 일부 반영됩니다.  
예를 들어 이송량과 확장 가능성이 높으면 분산형 구조가 유리해지고,  
병목 우려도가 높으면 병목 구간 강화 구조가 유리해지며,  
운영 단순성 필요도가 높으면 중앙 Stocker 중심 구조가 유리해지도록 설계했습니다.
""")

# =========================
# 가상 조건에 따른 점수 보정
# =========================
adjusted_scores = scores.copy()
for option in adjusted_scores.columns[1:]:
    adjusted_scores[option] = adjusted_scores[option].astype(float)

# A안: 중앙 Stocker 중심 구조
adjusted_scores.loc[0, "A안 중앙 Stocker 중심 구조"] += -0.2 * (transport_volume - 3)
adjusted_scores.loc[1, "A안 중앙 Stocker 중심 구조"] += -0.2 * (bottleneck_risk - 3)
adjusted_scores.loc[2, "A안 중앙 Stocker 중심 구조"] += -0.3 * (future_expansion - 3)
adjusted_scores.loc[3, "A안 중앙 Stocker 중심 구조"] += 0.3 * (simplicity_need - 3)
adjusted_scores.loc[4, "A안 중앙 Stocker 중심 구조"] += 0.2 * (simplicity_need - 3)

# B안: 구역별 분산 Stocker 구조
adjusted_scores.loc[0, "B안 구역별 분산 Stocker 구조"] += 0.2 * (transport_volume - 3)
adjusted_scores.loc[1, "B안 구역별 분산 Stocker 구조"] += 0.2 * (line_complexity - 3)
adjusted_scores.loc[2, "B안 구역별 분산 Stocker 구조"] += 0.3 * (future_expansion - 3)
adjusted_scores.loc[3, "B안 구역별 분산 Stocker 구조"] += -0.2 * (simplicity_need - 3)
adjusted_scores.loc[4, "B안 구역별 분산 Stocker 구조"] += -0.1 * (line_complexity - 3)

# C안: 병목 구간 강화 구조
adjusted_scores.loc[0, "C안 병목 구간 강화 구조"] += 0.3 * (transport_volume - 3)
adjusted_scores.loc[1, "C안 병목 구간 강화 구조"] += 0.2 * (bottleneck_risk - 3)
adjusted_scores.loc[2, "C안 병목 구간 강화 구조"] += -0.1 * (future_expansion - 3)
adjusted_scores.loc[3, "C안 병목 구간 강화 구조"] += -0.1 * (simplicity_need - 3)
adjusted_scores.loc[4, "C안 병목 구간 강화 구조"] += -0.2 * (bottleneck_risk - 3)

# 점수는 1점~5점 범위 안으로 제한
for option in adjusted_scores.columns[1:]:
    adjusted_scores[option] = adjusted_scores[option].clip(lower=1, upper=5).round(2)

st.subheader("가상 조건 반영 후 조정 점수")
st.write("""
아래 점수는 기본 점수에 사용자가 설정한 가상 라인 조건을 반영한 결과입니다.
""")

st.dataframe(adjusted_scores, use_container_width=True)

# =========================
# 가중치 입력
# =========================
st.header("4. 평가 기준 가중치 설정")

st.write("""
아래 슬라이더를 조정해 각 평가 기준의 중요도를 설정하세요.  
가중치가 높을수록 해당 기준이 최종 점수에 더 크게 반영됩니다.
""")

weights = {}

weights["처리 효율성"] = st.slider(
    "처리 효율성 중요도",
    min_value=0,
    max_value=100,
    value=30,
    help="이송 요청을 빠르고 많이 처리할 수 있는지를 의미합니다."
)

weights["안정성"] = st.slider(
    "안정성 중요도",
    min_value=0,
    max_value=100,
    value=25,
    help="특정 지점의 병목이나 운영 불안정성에 얼마나 강한지를 의미합니다."
)

weights["확장성"] = st.slider(
    "확장성 중요도",
    min_value=0,
    max_value=100,
    value=20,
    help="향후 생산량 증가나 장비 추가에 대응할 수 있는지를 의미합니다."
)

weights["운영 단순성"] = st.slider(
    "운영 단순성 중요도",
    min_value=0,
    max_value=100,
    value=15,
    help="관리와 모니터링이 얼마나 쉬운지를 의미합니다."
)

weights["구축 난이도"] = st.slider(
    "구축 난이도 중요도",
    min_value=0,
    max_value=100,
    value=10,
    help="초기 설계와 구축이 얼마나 단순한지를 의미합니다."
)

total_weight = sum(weights.values())

# =========================
# 점수 계산
# =========================
st.header("5. 설계안별 가중합 점수 계산")

if total_weight == 0:
    st.error("가중치가 모두 0입니다. 하나 이상의 기준에 가중치를 부여하세요.")
else:
    result = {}

    for option in adjusted_scores.columns[1:]:
        weighted_score = 0

        for i, criterion in enumerate(adjusted_scores["평가 기준"]):
            criterion_score = adjusted_scores.loc[i, option]
            criterion_weight = weights[criterion]
            weighted_score += criterion_score * criterion_weight

        result[option] = round(weighted_score / total_weight, 2)

    result_df = pd.DataFrame({
        "설계안": list(result.keys()),
        "가중합 점수": list(result.values())
    }).sort_values(by="가중합 점수", ascending=False)

    st.dataframe(result_df, use_container_width=True)

    st.bar_chart(
        data=result_df.set_index("설계안"),
        y="가중합 점수"
    )

    best_option = result_df.iloc[0]["설계안"]
    best_score = result_df.iloc[0]["가중합 점수"]

    st.success(f"현재 조건과 평가 기준에서 가장 적합한 설계안은 **{best_option}**입니다. 점수: {best_score}")

    # =========================
    # 해석
    # =========================
    st.header("6. 결과 해석")

    if "중앙" in best_option:
        st.write("""
        현재 조건에서는 **운영 단순성**과 **구축 난이도**가 상대적으로 중요하게 반영된 결과입니다.  
        중앙 Stocker 중심 구조는 구조가 단순하고 초기 구축 부담이 낮다는 장점이 있지만,  
        이송량 증가, 라인 복잡도 상승, 향후 확장성 측면에서는 한계가 있을 수 있습니다.
        """)
    elif "분산" in best_option:
        st.write("""
        현재 조건에서는 **처리 효율성**, **안정성**, **확장성**이 균형 있게 반영된 결과입니다.  
        구역별 분산 Stocker 구조는 관리 복잡도는 증가하지만,  
        이송 대기 분산과 장기 확장성 측면에서 유리한 설계안으로 볼 수 있습니다.
        """)
    else:
        st.write("""
        현재 조건에서는 **처리 효율성**과 **병목 대응력**이 강하게 반영된 결과입니다.  
        병목 구간 강화 구조는 특정 핵심 구간의 처리 능력을 높이는 데 유리하지만,  
        조건 변화에 대한 유연성과 전체 확장성은 제한될 수 있습니다.
        """)

# =========================
# AI 활용 방식
# =========================
st.header("7. AI 활용 방식")

st.write("""
본 프로젝트에서 AI는 다음과 같은 방식으로 활용할 수 있습니다.

- AMHS 직무 개념 정리
- 자동 물류 설계안 후보 도출
- 평가 기준 후보 정리
- 각 설계안의 장단점과 리스크 검토
- 웹앱 코드 작성 보조
- 결과 해석 문장 정리

단, 최종 프로젝트 범위, 평가 기준, 가중치 구조, 설계안 선택 방식은 직접 판단해야 합니다.
""")

# =========================
# 한계 및 배운 점
# =========================
st.header("8. 프로젝트 한계 및 배운 점")

st.markdown("""
### 한계

- 실제 SK하이닉스 AMHS 시스템을 재현한 것이 아닙니다.
- 실제 FAB 구조, 장비 구성, 물류 경로, 운영 기준, 장애 대응 로직을 반영하지 않았습니다.
- 설계안 점수는 학습용 가상 기준입니다.
- 따라서 이 앱의 결과는 실제 현장 최적안을 의미하지 않습니다.
""")

