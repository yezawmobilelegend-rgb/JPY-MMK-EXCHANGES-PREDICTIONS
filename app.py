import os
import pandas as pd
import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Shwe Lal Taw - Subdealer Catalog",
    page_icon="🌾",
    layout="wide",
)

DATA_FILE = "products.csv"
IMAGE_FOLDER = "product_images"
os.makedirs(IMAGE_FOLDER, exist_ok=True)


def init_sample_data() -> pd.DataFrame:
    """Create initial sample CSV if it does not exist."""
    sample_rows = [
        {
            "code": "SLT-F01",
            "name": "ယူရီးယား ဓာတ်မြေဩဇာ (46:0:0)",
            "category": "ဓာတ်မြေဩဇာ",
            "unit": "အိတ် (50 kg)",
            "price": 85000,
            "upd_price": 86500,
            "stock_status": "ရနိုင်သည်",
            "image_file": "urea.jpg",
            "note": "စပါးနှင့် သီးနှံမျိုးစုံ ကြီးထွားမှုအတွက်",
        },
        {
            "code": "SLT-F02",
            "name": "ကွန်ပေါင်း ဓာတ်မြေဩဇာ (15:15:15)",
            "category": "ဓာတ်မြေဩဇာ",
            "unit": "အိတ် (50 kg)",
            "price": 115000,
            "upd_price": 114000,
            "stock_status": "ရနိုင်သည်",
            "image_file": "npk_15.jpg",
            "note": "အမြစ်၊ ပင်စည်နှင့် အသီးအနှံ ညီညာစေရန်",
        },
        {
            "code": "SLT-P01",
            "name": "ပိုးသတ်ဆေး - အထွေထွေဖျက်ပိုး",
            "category": "စိုက်ပျိုးရေးဆေး",
            "unit": "ဘူး (500 ml)",
            "price": 14500,
            "upd_price": 15000,
            "stock_status": "ရနိုင်သည်",
            "image_file": "insecticide_01.jpg",
            "note": "စုပ်စားပိုးနှင့် ကိုက်ဖြတ်ပိုးများအတွက်",
        },
        {
            "code": "SLT-P02",
            "name": "မှိုသတ်ဆေး - မျိုးစေ့/ရွက်ဖျန်း",
            "category": "စိုက်ပျိုးရေးဆေး",
            "unit": "ထုပ် (250 g)",
            "price": 12000,
            "upd_price": 12000,
            "stock_status": "လက်ကျန်နည်း",
            "image_file": "fungicide_01.jpg",
            "note": "ရွက်ခြောက်၊ မှိုရောဂါ ကာကွယ်နှိမ်နင်းရန်",
        },
    ]
    df = pd.DataFrame(sample_rows)
    df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")
    return df


def load_data() -> pd.DataFrame:
    if not os.path.exists(DATA_FILE):
        return init_sample_data()
    df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
    for col in ["code", "name", "category", "unit", "stock_status", "image_file", "note"]:
        if col not in df.columns:
            df[col] = ""
        df[col] = df[col].fillna("").astype(str)
    for num_col in ["price", "upd_price"]:
        if num_col not in df.columns:
            df[num_col] = 0
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce").fillna(0).astype(int)
    return df


def save_data(df: pd.DataFrame) -> None:
    df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")


def format_mmk(amount: int) -> str:
    return f"{amount:,} ကျပ်"


def render_product_image(image_filename: str):
    path = os.path.join(IMAGE_FOLDER, image_filename.strip()) if image_filename else ""
    if path and os.path.exists(path):
        try:
            img = Image.open(path)
            st.image(img, use_container_width=True)
            return
        except Exception:
            pass
    st.info("ပုံမရှိသေးပါ (product_images ဖိုဒါထဲတွင် ပုံထည့်ပါ)")


# Header
st.title("🌾 Shwe Lal Taw — Subdealer Price & Product Catalog")
st.caption("စိုက်ပျိုးရေးဆေးနှင့် ဓာတ်မြေဩဇာ ဖြန့်ချိရေးလုပ်ငန်း | ပစ္စည်းအမျိုးအစား၊ ပုံ၊ ဈေးနှုန်းနှင့် UPD ဈေးနှုန်းများ")

df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 ရှာဖွေရန် / စစ်ထုတ်ရန်")
search_query = st.sidebar.text_input("ပစ္စည်းအမည် သို့မဟုတ် ကုဒ် ရှာရန်", "").strip().lower()

categories = ["အားလုံး"] + sorted([c for c in df["category"].unique() if c])
selected_category = st.sidebar.selectbox("အမျိုးအစား", categories)

statuses = ["အားလုံး"] + sorted([s for s in df["stock_status"].unique() if s])
selected_status = st.sidebar.selectbox("ရရှိနိုင်မှု အခြေအနေ", statuses)

# Apply Filters
filtered_df = df.copy()
if selected_category != "အားလုံး":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]
if selected_status != "အားလုံး":
    filtered_df = filtered_df[filtered_df["stock_status"] == selected_status]
if search_query:
    mask = (
        filtered_df["name"].str.lower().str.contains(search_query, na=False)
        | filtered_df["code"].str.lower().str.contains(search_query, na=False)
        | filtered_df["note"].str.lower().str.contains(search_query, na=False)
    )
    filtered_df = filtered_df[mask]

# Summary Metrics
m1, m2, m3 = st.columns(3)
m1.metric("စုစုပေါင်း ပစ္စည်းအမျိုးအစား", f"{len(filtered_df)} မျိုး")
m2.metric("ဓာတ်မြေဩဇာ", f"{len(filtered_df[filtered_df['category'] == 'ဓာတ်မြေဩဇာ'])} မျိုး")
m3.metric("စိုက်ပျိုးရေးဆေး", f"{len(filtered_df[filtered_df['category'] == 'စိုက်ပျိုးရေးဆေး'])} မျိုး")

st.divider()

# Tabs: Catalog View vs Price Update / Add Product
tab_catalog, tab_manage = st.tabs(["📦 Subdealer Catalog (ပုံ + ဈေးနှုန်း + UPD)", "✏️ ဈေးနှုန်း / ပစ္စည်း စီမံခန့်ခွဲရန်"])

with tab_catalog:
    if filtered_df.empty:
        st.warning("ရှာဖွေမှုနှင့် ကိုက်ညီသော ပစ္စည်းမတွေ့ရှိပါ။")
    else:
        cols_per_row = 3
        rows = [filtered_df.iloc[i : i + cols_per_row] for i in range(0, len(filtered_df), cols_per_row)]
        for row_df in rows:
            cols = st.columns(cols_per_row)
            for idx, (_, item) in enumerate(row_df.iterrows()):
                with cols[idx]:
                    with st.container(border=True):
                        render_product_image(item["image_file"])
                        st.markdown(f"**{item['name']}**")
                        st.caption(f"ကုဒ်: `{item['code']}` | အမျိုးအစား: {item['category']} | ယူနစ်: {item['unit']}")

                        diff = int(item["upd_price"]) - int(item["price"])
                        if diff > 0:
                            delta_str = f"+{diff:,} ကျပ် (တက်)"
                        elif diff < 0:
                            delta_str = f"{diff:,} ကျပ် (ကျ)"
                        else:
                            delta_str = "ပြောင်းလဲမှုမရှိ"

                        c_price, c_upd = st.columns(2)
                        c_price.metric("မူလဈေးနှုန်း", format_mmk(int(item["price"])))
                        c_upd.metric("UPD ဈေးနှုန်း", format_mmk(int(item["upd_price"])), delta=delta_str)

                        st.write(f"**အခြေအနေ:** {item['stock_status']}")
                        if item["note"]:
                            st.write(f"**မှတ်ချက်:** {item['note']}")

        st.subheader("📋 ဈေးနှုန်းစာရင်း အကျဉ်းချုပ် (Table)")
        display_table = filtered_df[["code", "name", "category", "unit", "price", "upd_price", "stock_status"]].rename(
            columns={
                "code": "ကုဒ်",
                "name": "ပစ္စည်းအမည်",
                "category": "အမျိုးအစား",
                "unit": "ယူနစ်",
                "price": "မူလဈေး (ကျပ်)",
                "upd_price": "UPD ဈေး (ကျပ်)",
                "stock_status": "အခြေအနေ",
            }
        )
        st.dataframe(display_table, use_container_width=True, hide_index=True)

with tab_manage:
    st.subheader("➕ ပစ္စည်းအသစ် ထည့်သွင်းရန်")
    with st.form("add_product_form", clear_on_submit=True):
        f1, f2, f3 = st.columns(3)
        new_code = f1.text_input("ပစ္စည်းကုဒ် *", placeholder="ဥပမာ - SLT-F03")
        new_name = f2.text_input("ပစ္စည်းအမည် *", placeholder="ဥပမာ - ပိုတက်ရှ် ဓာတ်မြေဩဇာ")
        new_cat = f3.selectbox("အမျိုးအစား", ["ဓာတ်မြေဩဇာ", "စိုက်ပျိုးရေးဆေး", "အခြား"])

        f4, f5, f6, f7 = st.columns(4)
        new_unit = f4.text_input("ယူနစ်", placeholder="ဥပမာ - အိတ် (50 kg) / ဘူး (1 L)")
        new_price = f5.number_input("မူလဈေးနှုန်း (ကျပ်)", min_value=0, step=500, value=0)
        new_upd = f6.number_input("UPD ဈေးနှုန်း (ကျပ်)", min_value=0, step=500, value=0)
        new_status = f7.selectbox("ရရှိနိုင်မှု", ["ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"])

        new_note = st.text_input("မှတ်ချက် / အသုံးပြုပုံ အကျဉ်း", placeholder="ဥပမာ - အသီးအနှံ အရည်အသွေးကောင်းစေရန်")
        uploaded_img = st.file_uploader("ပစ္စည်းပုံ တင်ရန် (JPG, PNG)", type=["jpg", "jpeg", "png"])

        submitted = st.form_submit_button("သိမ်းဆည်းမည်")
        if submitted:
            if not new_code.strip() or not new_name.strip():
                st.error("ပစ္စည်းကုဒ်နှင့် ပစ္စည်းအမည် ထည့်သွင်းရန် လိုအပ်ပါသည်။")
            else:
                img_filename = ""
                if uploaded_img is not None:
                    ext = os.path.splitext(uploaded_img.name)[1].lower() or ".jpg"
                    safe_code = "".join(c for c in new_code.strip() if c.isalnum() or c in ("-", "_"))
                    img_filename = f"{safe_code}{ext}"
                    with open(os.path.join(IMAGE_FOLDER, img_filename), "wb") as f:
                        f.write(uploaded_img.getbuffer())

                new_row = pd.DataFrame(
                    [
                        {
                            "code": new_code.strip(),
                            "name": new_name.strip(),
                            "category": new_cat,
                            "unit": new_unit.strip(),
                            "price": int(new_price),
                            "upd_price": int(new_upd),
                            "stock_status": new_status,
                            "image_file": img_filename,
                            "note": new_note.strip(),
                        }
                    ]
                )
                updated_df = pd.concat([df, new_row], ignore_index=True)
                save_data(updated_df)
                st.success("ပစ္စည်းအသစ် ထည့်သွင်းပြီးပါပြီ။")
                st.rerun()

    st.divider()
    st.subheader("📝 ရှိပြီးသား ပစ္စည်းများ၏ ဈေးနှုန်းနှင့် UPD ဈေးနှုန်း ပြင်ဆင်ရန်")
    st.caption("ဇယားထဲမှ ဈေးနှုန်း သို့မဟုတ် အချက်အလက်များကို တိုက်ရိုက်ပြင်ပြီး အောက်မှ 'ပြင်ဆင်ချက်များ သိမ်းမည်' ကို နှိပ်ပါ။")

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "code": "ကုဒ်",
            "name": "ပစ္စည်းအမည်",
            "category": "အမျိုးအစား",
            "unit": "ယူနစ်",
            "price": st.column_config.NumberColumn("မူလဈေး (ကျပ်)", format="%d"),
            "upd_price": st.column_config.NumberColumn("UPD ဈေး (ကျပ်)", format="%d"),
            "stock_status": "အခြေအနေ",
            "image_file": "ပုံဖိုင်အမည်",
            "note": "မှတ်ချက်",
        },
    )

    if st.button("ပြင်ဆင်ချက်များ သိမ်းမည်", type="primary"):
        save_data(edited_df)
        st.success("ဈေးနှုန်းနှင့် ပစ္စည်းစာရင်းများကို သိမ်းဆည်းပြီးပါပြီ။")
        st.rerun()
