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

# ပစ္စည်းအမျိုးအစား (၅) မျိုး သတ်မှတ်ခြင်း
CATEGORIES = [
    "ပေါင်းသတ်ဆေးများ",
    "ပိုးသတ်ဆေးများ",
    "မှိုနှင့်ဘတ်တီးရီးယားသတ်ဆေးများ",
    "အားဆေးများ",
    "ဓာတ်မြေဩဇာများ",
]


def get_logo_path() -> str | None:
    """ဖိုဒါထဲရှိ Logo ဖိုင်ကို ရှာဖွေခြင်း"""
    for filename in ["logo.png", "logo.jpg", "669.jpg"]:
        if os.path.exists(filename):
            return filename
    return None


def init_sample_data() -> pd.DataFrame:
    """အမျိုးအစား (၅) မျိုးလုံးပါဝင်သော နမူနာဒေတာ ဖန်တီးခြင်း"""
    sample_rows = [
        {
            "code": "SLT-H01",
            "name": "ပေါင်းသတ်ဆေး - စပါးခင်းသုံး (ရွက်ပြန့်/မြက်မုန်ညင်း)",
            "category": "ပေါင်းသတ်ဆေးများ",
            "unit": "ဘူး (500 ml)",
            "price": 16000,
            "upd_price": 16500,
            "stock_status": "ရနိုင်သည်",
            "image_file": "herbicide_01.jpg",
            "note": "စပါးစိုက်ခင်း ပေါင်းမြက်ကာကွယ်နှိမ်နင်းရန်",
        },
        {
            "code": "SLT-I01",
            "name": "ပိုးသတ်ဆေး - ဆစ်ပိုးနှင့် ရွက်လိပ်ပိုးသတ်ဆေး",
            "category": "ပိုးသတ်ဆေးများ",
            "unit": "ဘူး (500 ml)",
            "price": 14500,
            "upd_price": 15000,
            "stock_status": "ရနိုင်သည်",
            "image_file": "insecticide_01.jpg",
            "note": "စုပ်စားပိုးနှင့် ကိုက်ဖြတ်ပိုးများအတွက်",
        },
        {
            "code": "SLT-FB01",
            "name": "မှိုနှင့်ဘတ်တီးရီးယားသတ်ဆေး - ရွက်ခြောက်ရောဂါကာကွယ်ဆေး",
            "category": "မှိုနှင့်ဘတ်တီးရီးယားသတ်ဆေးများ",
            "unit": "ထုပ် (250 g)",
            "price": 12000,
            "upd_price": 12000,
            "stock_status": "ရနိုင်သည်",
            "image_file": "fungicide_01.jpg",
            "note": "ဘတ်တီးရီးယားရွက်ခြောက်နှင့် မှိုရောဂါများအတွက်",
        },
        {
            "code": "SLT-T01",
            "name": "အားဆေး - ပင်ပွားစုံ အရွက်ဖျန်းအားဆေး",
            "category": "အားဆေးများ",
            "unit": "ဘူး (1 L)",
            "price": 18000,
            "upd_price": 17500,
            "stock_status": "ရနိုင်သည်",
            "image_file": "tonic_01.jpg",
            "note": "အပင်သန်မာစေပြီး အနှံထွက်အားကောင်းစေရန်",
        },
        {
            "code": "SLT-F01",
            "name": "ယူရီးယား ဓာတ်မြေဩဇာ (46:0:0)",
            "category": "ဓာတ်မြေဩဇာများ",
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
            "category": "ဓာတ်မြေဩဇာများ",
            "unit": "အိတ် (50 kg)",
            "price": 115000,
            "upd_price": 114000,
            "stock_status": "လက်ကျန်နည်း",
            "image_file": "npk_15.jpg",
            "note": "အမြစ်၊ ပင်စည်နှင့် အသီးအနှံ ညီညာစေရန်",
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


# --- Header with Logo ---
logo_path = get_logo_path()
head_col1, head_col2 = st.columns([1.2, 5.8], vertical_alignment="center")

with head_col1:
    if logo_path:
        st.image(logo_path, width=150)
    else:
        st.markdown("## 🌾")

with head_col2:
    st.markdown(
        """
        <h1 style='margin-bottom: 0; color: #1E5631;'>ရွှေလယ်တော (GOLDEN FARM)</h1>
        <h4 style='margin-top: 4px; color: #B8860B;'>Subdealer Price & Product Catalog</h4>
        <p style='color: gray; margin-top: 2px;'>စိုက်ပျိုးရေးဆေးနှင့် ဓာတ်မြေဩဇာ ဖြန့်ချိရေးလုပ်ငန်း | ပစ္စည်းအမျိုးအစား၊ ပုံ၊ ဈေးနှုန်းနှင့် UPD ဈေးနှုန်းများ</p>
        """,
        unsafe_allow_html=True,
    )

df = load_data()

# --- Sidebar with Logo & Filters ---
if logo_path:
    st.sidebar.image(logo_path, use_container_width=True)
st.sidebar.markdown("---")
st.sidebar.header("🔍 ရှာဖွေရန် / စစ်ထုတ်ရန်")
search_query = st.sidebar.text_input("ပစ္စည်းအမည် သို့မဟုတ် ကုဒ် ရှာရန်", "").strip().lower()

category_options = ["အားလုံး"] + CATEGORIES
selected_category = st.sidebar.selectbox("ပစ္စည်းအမျိုးအစား ရွေးချယ်ရန်", category_options)

statuses = ["အားလုံး", "ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"]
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

# --- Summary Metrics by 5 Categories ---
st.markdown("### 📊 အမျိုးအစားအလိုက် ပစ္စည်းစာရင်း အကျဉ်းချုပ်")
m_cols = st.columns(6)
m_cols[0].metric("စုစုပေါင်း", f"{len(df)} မျိုး")
for i, cat in enumerate(CATEGORIES):
    count = len(df[df["category"] == cat])
    short_label = cat.replace("များ", "")
    m_cols[i + 1].metric(short_label, f"{count} မျိုး")

st.divider()

# --- Main Tabs ---
tab_catalog, tab_manage = st.tabs(
    ["📦 Subdealer Catalog (ပုံ + ဈေးနှုန်း + UPD)", "✏️ ဈေးနှုန်း / ပစ္စည်း စီမံခန့်ခွဲရန်"]
)

with tab_catalog:
    # Category Quick Filter Pills (Radio horizontal)
    quick_cat = st.radio(
        "အမျိုးအစားအလိုက် အမြန်ကြည့်ရှုရန် -",
        options=["အားလုံး"] + CATEGORIES,
        index=(["အားလုံး"] + CATEGORIES).index(selected_category),
        horizontal=True,
    )

    view_df = filtered_df if quick_cat == selected_category else df[df["category"] == quick_cat] if quick_cat != "အားလုံး" else df
    if selected_status != "အားလုံး":
        view_df = view_df[view_df["stock_status"] == selected_status]
    if search_query:
        mask = (
            view_df["name"].str.lower().str.contains(search_query, na=False)
            | view_df["code"].str.lower().str.contains(search_query, na=False)
            | view_df["note"].str.lower().str.contains(search_query, na=False)
        )
        view_df = view_df[mask]

    if view_df.empty:
        st.warning("ရွေးချယ်ထားသော အမျိုးအစား/ရှာဖွေမှုနှင့် ကိုက်ညီသော ပစ္စည်းမတွေ့ရှိပါ။")
    else:
        # အမျိုးအစားအလိုက် ခေါင်းစဉ်ခွဲ၍ Card များပြသခြင်း
        cats_to_show = CATEGORIES if quick_cat == "အားလုံး" else [quick_cat]
        for cat_name in cats_to_show:
            cat_items = view_df[view_df["category"] == cat_name]
            if cat_items.empty:
                continue

            st.subheader(f"🌿 {cat_name} ({len(cat_items)} မျိုး)")
            cols_per_row = 3
            rows = [cat_items.iloc[i : i + cols_per_row] for i in range(0, len(cat_items), cols_per_row)]
            for row_df in rows:
                cols = st.columns(cols_per_row)
                for idx, (_, item) in enumerate(row_df.iterrows()):
                    with cols[idx]:
                        with st.container(border=True):
                            render_product_image(item["image_file"])
                            st.markdown(f"**{item['name']}**")
                            st.caption(f"ကုဒ်: `{item['code']}` | ယူနစ်: {item['unit']}")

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
            st.markdown("---")

        st.subheader("📋 ဈေးနှုန်းစာရင်း အကျဉ်းချုပ် (Table)")
        display_table = view_df[["code", "name", "category", "unit", "price", "upd_price", "stock_status"]].rename(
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
        new_code = f1.text_input("ပစ္စည်းကုဒ် *", placeholder="ဥပမာ - SLT-H02")
        new_name = f2.text_input("ပစ္စည်းအမည် *", placeholder="ဥပမာ - ရွက်ပြန့်ပေါင်းသတ်ဆေး")
        new_cat = f3.selectbox("ပစ္စည်းအမျိုးအစား *", CATEGORIES)

        f4, f5, f6, f7 = st.columns(4)
        new_unit = f4.text_input("ယူနစ်", placeholder="ဥပမာ - အိတ် (50 kg) / ဘူး (500 ml)")
        new_price = f5.number_input("မူလဈေးနှုန်း (ကျပ်)", min_value=0, step=500, value=0)
        new_upd = f6.number_input("UPD ဈေးနှုန်း (ကျပ်)", min_value=0, step=500, value=0)
        new_status = f7.selectbox("ရရှိနိုင်မှု", ["ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"])

        new_note = st.text_input("မှတ်ချက် / အသုံးပြုပုံ အကျဉ်း", placeholder="ဥပမာ - စပါးခင်းသုံး ပေါင်းသတ်ဆေး")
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
    st.caption("ဇယားထဲမှ အမျိုးအစား၊ ဈေးနှုန်း သို့မဟုတ် အချက်အလက်များကို တိုက်ရိုက်ပြင်ပြီး အောက်မှ 'ပြင်ဆင်ချက်များ သိမ်းမည်' ကို နှိပ်ပါ။")

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "code": "ကုဒ်",
            "name": "ပစ္စည်းအမည်",
            "category": st.column_config.SelectboxColumn(
                "အမျိုးအစား",
                options=CATEGORIES,
                required=True,
            ),
            "unit": "ယူနစ်",
            "price": st.column_config.NumberColumn("မူလဈေး (ကျပ်)", format="%d"),
            "upd_price": st.column_config.NumberColumn("UPD ဈေး (ကျပ်)", format="%d"),
            "stock_status": st.column_config.SelectboxColumn(
                "အခြေအနေ",
                options=["ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"],
            ),
            "image_file": "ပုံဖိုင်အမည်",
            "note": "မှတ်ချက်",
        },
    )

    if st.button("ပြင်ဆင်ချက်များ သိမ်းမည်", type="primary"):
        save_data(edited_df)
        st.success("ဈေးနှုန်းနှင့် ပစ္စည်းစာရင်းများကို သိမ်းဆည်းပြီးပါပြီ။")
        st.rerun()
