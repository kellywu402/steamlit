import streamlit as st
import numpy as np

st.set_page_config(page_title="管理方格·培训小程序", layout="centered")

st.title("管理方格 · 培训小程序（MVP）")
st.caption("训练用途｜水=任务  肥=人心  苗=团队｜结果随情境变化，建议仅作改进参考。")

# 1) 情境筛选
st.subheader("情境设置")
maturity = st.selectbox("团队成熟度", ["低", "中", "高"])
pressure = st.selectbox("当前压力", ["平稳", "冲刺"])
mode = st.selectbox("协作方式", ["线下", "远程/混合"])

st.markdown("---")

# 2) 问卷
st.subheader("问卷（1=非常不同意，9=非常同意）")
q_task = [
    "我为工作设定清晰的完成标准",
    "对进度落后的任务会及时调整节奏或资源",
    "用数据/看板跟踪结果而非仅靠口头",
    "出现质量缺陷我会立刻纠偏",
    "我会把复杂任务拆成SOP/清单",
    "关键时刻能果断收敛目标保证交付"
]
q_people = [
    "我定期做1:1交流了解阻碍与情绪",
    "在规则内为合理特殊情况提供支持",
    "我给出具体而及时的正向反馈",
    "重大变更前我解释‘为什么’",
    "冲刺后我会安排恢复（调休/轮岗/复盘）",
    "我鼓励互助并公开认可协作行为"
]

def ask_block(title, qs):
    st.markdown(f"**{title}**")
    scores=[]
    for i,q in enumerate(qs,1):
        s = st.slider(f"{i}. {q}", 1, 9, 5, key=f"{title}-{i}")
        scores.append(s)
    return np.mean(scores)

x = ask_block("对任务的关心（X）", q_task)
y = ask_block("对人的关心（Y）", q_people)

if st.button("生成结果与建议"):
    x_int = int(round(x))
    y_int = int(round(y))

    # 类型判定
    if x_int <=3 and y_int <=3:
        typ = "(1,1) 贫乏型"
    elif x_int <=3 and y_int >=7:
        typ = "(1,9) 乡村俱乐部型"
    elif x_int >=7 and y_int <=3:
        typ = "(9,1) 任务型"
    elif 4<=x_int<=6 and 4<=y_int<=6:
        typ = "(5,5) 中间型"
    elif x_int >=7 and y_int >=7:
        typ = "(9,9) 团队型"
    else:
        # 落在边缘，给最近含义
        if x_int+y_int >= 14:
            typ = "向(9,9) 靠近（双高边界）"
        else:
            typ = "过渡带（建议从短板一侧发力）"

    st.markdown("### 结果")
    st.metric("X 对任务的关心", f"{x:.1f} / 9")
    st.metric("Y 对人的关心", f"{y:.1f} / 9")
    st.success(f"判定：{typ}")

    # 建议引擎（简版）
    advice = []
    def add(*lines): advice.extend(list(lines))

    if "(1,1)" in typ:
        add("**补短板**：建立‘今日3件事’与每周固定1:1；",
            "**防极端**：每周一次任务看板+一次情绪雷达；",
            "**随景换管**：成熟度低→指导/指令型，两周后视达标率进阶。")
    elif "(1,9)" in typ:
        add("**补短板**：引入1–2个SMART目标与每日10分钟站会；",
            "**防极端**：保留关怀，但团建前用5分钟对齐下周重点；",
            "**随景换管**：提升任务清晰度→逐步转参与/团队型。")
    elif "(5,5)" in typ:
        add("**补短板**：写清‘底线标准’与固定‘关怀措施’；",
            "**防极端**：每月挑1个流程上台阶（标准更清，人性不减）；",
            "**随景换管**：成熟度升高后释放决策权→参与/授权型。")
    elif "(9,1)" in typ:
        add("**补短板**：加入‘人性阀’：异常单设情境备注+人工复核；",
            "**防极端**：冲刺后48小时内复盘+恢复；",
            "**随景换管**：危机期用任务型，平稳期回团队型。")
    else: # (9,9) 或靠近
        add("**维持**：OKR+复盘、跨岗互教、轮值晨会；",
            "**风险**：防止持续高强度透支，设置季度‘恢复周’；",
            "**工具**：普及AI/BI，数据自助，让协作更顺。")

    # 情境微调
    if pressure=="冲刺":
        advice.insert(0, "【情境加注：冲刺期】优先明确关键交付与节奏，降噪‘非关键任务’。")
    if maturity=="低":
        advice.insert(0, "【情境加注：团队成熟度低】提高任务指导频率，缩短反馈周期。")
    if mode.startswith("远程"):
        advice.append("【远程建议】固定异步更新（看板/录屏）+ 每周一次同步澄清会。")

    st.markdown("### 建议（调水施肥三步法）")
    for a in advice:
        st.write("- " + a)

    st.markdown("### 本周三件事（行动卡）")
    st.write("1) 今天把‘底线标准/或最小目标’写在看板上并对齐；")
    st.write("2) 安排一次1:1（15分钟）问两个问题：最难的事？最想要的支持？")
    st.write("3) 选一个流程上台阶（更清晰/更人性化），周五前复盘产出。")
