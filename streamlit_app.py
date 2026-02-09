import streamlit as st
import pandas as pd

# 1. 页面配置
st.set_page_config(page_title="終焉のヒカリ - 建造计算器", page_icon="🏗️")

# 2. 模拟升级数据（实际开发时可以读取Excel或数据库）
# 假设等级从1-10级的资源消耗曲线
data = {
    "Level": list(range(1, 11)),
    "Food": [1000, 2500, 6000, 15000, 35000, 80000, 180000, 400000, 900000, 2000000],
    "Wood": [800, 2000, 5000, 12000, 28000, 65000, 150000, 350000, 800000, 1800000],
    "Steel": [0, 0, 1000, 3000, 8000, 20000, 50000, 120000, 300000, 700000],
    "Time_Min": [5, 15, 45, 120, 360, 720, 1440, 2880, 4320, 7200]
}
df_costs = pd.DataFrame(data)

# 3. 侧边栏：基础设置
st.sidebar.header("🏗️ 建造指挥部")
building_type = st.sidebar.selectbox("选择建筑类型", ["总部大楼", "科研中心", "兵营"])
st.sidebar.info("提示：当前数据为测试版，仅供参考。")

# 4. 主界面：输入区域
st.title("🧟 末世建造资源计算器")
st.write(f"指挥官，请规划 **{building_type}** 的升级蓝图：")

col1, col2 = st.columns(2)
with col1:
    current_lv = st.number_input("当前等级", min_value=1, max_value=9, value=1)
with col2:
    target_lv = st.number_input("目标等级", min_value=current_lv+1, max_value=10, value=current_lv+1)

# 5. 核心计算逻辑
# 计算从当前等级到目标等级的总消耗
mask = (df_costs['Level'] > current_lv) & (df_costs['Level'] <= target_lv)
total_food = df_costs.loc[mask, 'Food'].sum()
total_wood = df_costs.loc[mask, 'Wood'].sum()
total_steel = df_costs.loc[mask, 'Steel'].sum()
total_time_min = df_costs.loc[mask, 'Time_Min'].sum()

# 6. 结果展示
st.subheader("📊 预计总消耗")
c1, c2, c3 = st.columns(3)
c1.metric("🍞 粮食", f"{total_food:,}")
c2.metric("🪵 木材", f"{total_wood:,}")
c3.metric("🔩 钢铁", f"{total_steel:,}")

# 时间格式化
days = total_time_min // 1440
hours = (total_time_min % 1440) // 60
st.warning(f"⏳ **预计总工期：{days}天 {hours}小时**")

# 7. 进阶功能：库存缺口检查
st.divider()
st.subheader("🎒 仓库核对")
my_food = st.number_input("我当前拥有的粮食", min_value=0, value=0)

if my_food < total_food:
    st.error(f"⚠️ 粮食缺口：{total_food - my_food:,} ！建议前往采集或打开补给包。")
else:
    st.success("✅ 粮食充足，随时可以开工！")

# 8. 图表展示（Streamlit自带图表）
if st.checkbox("查看升级消耗曲线"):
    st.line_chart(df_costs.set_index("Level")[["Food", "Wood", "Steel"]])

