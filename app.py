import base64
from datetime import datetime
import io
import os
import pandas as pd
import streamlit as st
from PIL import Image, ImageDraw

DATA_FILE = "products.csv"
ORDERS_FILE = "orders.csv"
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

ORDER_STATUSES = ["အသစ်ဝင်", "အတည်ပြုပြီး", "ပို့ပြီး", "ပယ်ဖျက်"]


def load_logo_image() -> Image.Image | None:
    """ဖိုဒါထဲရှိ Logo ဖိုင်ကို ဦးစားပေးရှာဖွေပြီး မရှိပါက Default Logo ဖန်တီးခြင်း"""
    for filename in ["logo.png", "logo.jpg", "669_2.jpg", "669.jpg"]:
        if os.path.exists(filename):
            try:
                return Image.open(filename)
            except Exception:
                pass

    img = Image.new("RGB", (512, 512), "white")
    draw = ImageDraw.Draw(img)
    draw.ellipse([40, 25, 472, 457], outline="#1E5631", width=12)
    draw.ellipse([62, 47, 450, 435], outline="#1E5631", width=4)
    draw.pieslice([70, 290, 442, 450], start=0, end=180, fill="#1E5631")
    draw.arc([85, 310, 427, 430], start=15, end=165, fill="#D49A2A", width=8)
    for cx, h_scale in [(256, 1.0), (175, 0.78), (337, 0.78)]:
        top_y = int(310 - 195 * h_scale)
        draw.line([(cx, 310), (cx, top_y)], fill="#D49A2A", width=7)
        for step in range(5):
            y_pos = int(290 - step * 32 * h_scale)
            spread = int((26 - step * 3.5) * h_scale)
            draw.polygon([(cx, y_pos), (cx - spread, y_pos - 12), (cx - 4, y_pos + 6)], fill="#D49A2A")
            draw.polygon([(cx, y_pos), (cx + spread, y_pos - 12), (cx + 4, y_pos + 6)], fill="#D49A2A")
    return img


def image_to_base64(img: Image.Image) -> str:
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("utf-8")


logo_img = load_logo_image()
logo_b64 = image_to_base64(logo_img) if logo_img else ""

st.set_page_config(
    page_title="ရွှေလယ်တော",
    page_icon=logo_img if logo_img else "🌾",
    layout="wide",
)

st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        [data-testid="stStatusWidget"] {display: none;}
        .slt-hero-card {
            display: flex;
            align-items: center;
            gap: 24px;
            background: linear-gradient(135deg, #f4f9f5 0%, #fffdf5 100%);
            border: 2px solid #1E5631;
            border-radius: 16px;
            padding: 18px 26px;
            margin-bottom: 18px;
            box-shadow: 0 4px 14px rgba(30, 86, 49, 0.08);
        }
        .slt-hero-logo {
            width: 118px;
            height: 118px;
            border-radius: 50%;
            object-fit: cover;
            border: 3px solid #D49A2A;
            background: #ffffff;
            flex-shrink: 0;
        }
        .slt-hero-name {
            font-size: 2.35rem;
            font-weight: 800;
            color: #1E5631;
            line-height: 1.2;
            margin: 0;
        }
        .slt-hero-tagline {
            font-size: 1rem;
            color: #555555;
            margin-top: 6px;
            margin-bottom: 0;
        }
        .slt-sidebar-brand {
            text-align: center;
            padding: 8px 0 4px 0;
        }
        .slt-sidebar-name {
            font-size: 1.35rem;
            font-weight: 800;
            color: #1E5631;
            margin-top: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def init_sample_data() -> pd.DataFrame:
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


def load_orders() -> pd.DataFrame:
    cols = [
        "order_id",
        "order_time",
        "subdealer_name",
        "address",
        "phone",
        "items_summary",
        "total_amount",
        "status",
        "remark",
    ]
    if not os.path.exists(ORDERS_FILE):
        return pd.DataFrame(columns=cols)
    odf = pd.read_csv(ORDERS_FILE, encoding="utf-8-sig")
    for c in cols:
        if c not in odf.columns:
            odf[c] = "" if c != "total_amount" else 0
        else:
            if c != "total_amount":
                odf[c] = odf[c].fillna("").astype(str)
    odf["total_amount"] = pd.to_numeric(odf["total_amount"], errors="coerce").fillna(0).astype(int)
    return odf[cols]


def save_orders(odf: pd.DataFrame) -> None:
    odf.to_csv(ORDERS_FILE, index=False, encoding="utf-8-sig")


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


# Session State for Cart
if "cart" not in st.session_state:
    st.session_state.cart = {}  # {code: qty}


def add_to_cart(code: str, qty: int = 1):
    st.session_state.cart[code] = st.session_state.cart.get(code, 0) + int(qty)


# --- Brand Banner ---
logo_html = (
    f'<img src="data:image/png;base64,{logo_b64}" class="slt-hero-logo" alt="ရွှေလယ်တော">'
    if logo_b64
    else ""
)
st.markdown(
    f"""
    <div class="slt-hero-card">
        {logo_html}
        <div>
            <div class="slt-hero-name">ရွှေလယ်တော</div>
            <p class="slt-hero-tagline">စိုက်ပျိုးရေးဆေးနှင့် ဓာတ်မြေဩဇာ ဖြန့်ချိရေး | ပစ္စည်းပုံ၊ ဈေးနှုန်း၊ UPD ဈေးနှုန်းနှင့် Order စနစ်</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

df = load_data()
orders_df = load_orders()

# --- Sidebar ---
if logo_img:
    st.sidebar.markdown('<div class="slt-sidebar-brand">', unsafe_allow_html=True)
    st.sidebar.image(logo_img, width=130)
    st.sidebar.markdown('<div class="slt-sidebar-name">ရွှေလယ်တော</div></div>', unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.header("🔍 ရှာဖွေရန် / စစ်ထုတ်ရန်")
search_query = st.sidebar.text_input("ပစ္စည်းအမည် သို့မဟုတ် ကုဒ် ရှာရန်", "").strip().lower()

category_options = ["အားလုံး"] + CATEGORIES
selected_category = st.sidebar.selectbox("ပစ္စည်းအမျိုးအစား ရွေးချယ်ရန်", category_options)

statuses = ["အားလုံး", "ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"]
selected_status = st.sidebar.selectbox("ရရှိနိုင်မှု အခြေအနေ", statuses)

cart_count = sum(st.session_state.cart.values())
new_orders_count = len(orders_df[orders_df["status"] == "အသစ်ဝင်"]) if not orders_df.empty else 0
st.sidebar.markdown("---")
st.sidebar.info(f"🛒 ခြင်းတောင်းထဲရှိ ပစ္စည်းအရေအတွက်: **{cart_count}** ခု\n\n📥 Order အသစ်ဝင်နေသော အရေအတွက်: **{new_orders_count}** ခု")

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

# --- Summary Metrics ---
st.markdown("### 📊 အမျိုးအစားအလိုက် ပစ္စည်းစာရင်း အကျဉ်းချုပ်")
m_cols = st.columns(6)
m_cols[0].metric("စုစုပေါင်း", f"{len(df)} မျိုး")
for i, cat in enumerate(CATEGORIES):
    count = len(df[df["category"] == cat])
    short_label = cat.replace("များ", "")
    m_cols[i + 1].metric(short_label, f"{count} မျိုး")

st.divider()

# --- Main Tabs ---
tab_catalog, tab_cart, tab_orders, tab_manage = st.tabs(
    [
        "📦 ပစ္စည်းစာရင်းနှင့် ဈေးနှုန်း",
        f"🛒 Order တင်ရန် ({cart_count})",
        f"📥 ဝင်လာသော Order များ ({len(orders_df)})",
        "✏️ ပစ္စည်းနှင့် ဈေးနှုန်း ပြင်ရန်",
    ]
)

# 1. Catalog Tab
with tab_catalog:
    quick_cat = st.radio(
        "အမျိုးအစားအလိုက် အမြန်ကြည့်ရှုရန် -",
        options=["အားလုံး"] + CATEGORIES,
        index=(["အားလုံး"] + CATEGORIES).index(selected_category),
        horizontal=True,
    )

    view_df = (
        filtered_df
        if quick_cat == selected_category
        else (df[df["category"] == quick_cat] if quick_cat != "အားလုံး" else df)
    )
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

                            q_col, b_col = st.columns([1, 2])
                            qty_val = q_col.number_input(
                                "အရေအတွက်",
                                min_value=1,
                                value=1,
                                step=1,
                                key=f"qty_{item['code']}_{idx}",
                                label_visibility="collapsed",
                            )
                            if b_col.button(
                                "➕ Order ထည့်မည်",
                                key=f"add_{item['code']}_{idx}",
                                use_container_width=True,
                            ):
                                add_to_cart(item["code"], qty_val)
                                st.toast(f"{item['name']} ({qty_val}) ကို Order စာရင်းထဲ ထည့်ပြီးပါပြီ။")
                                st.rerun()
            st.markdown("---")

# 2. Subdealer Order / Cart Tab
with tab_cart:
    st.subheader("🛒 Subdealer Order တင်ရန် စာရင်း")
    if not st.session_state.cart:
        st.info("Order တင်ရန် 'ပစ္စည်းစာရင်းနှင့် ဈေးနှုန်း' Tab ထဲမှ ပစ္စည်းများကို '➕ Order ထည့်မည်' နှိပ်၍ ရွေးချယ်ပါ။")
    else:
        price_basis = st.radio(
            "တွက်ချက်မည့် ဈေးနှုန်း အမျိုးအစား -",
            options=["UPD ဈေးနှုန်းဖြင့် တွက်မည်", "မူလဈေးနှုန်းဖြင့် တွက်မည်"],
            horizontal=True,
        )
        use_upd = price_basis == "UPD ဈေးနှုန်းဖြင့် တွက်မည်"

        cart_rows = []
        total_sum = 0
        for code, qty in list(st.session_state.cart.items()):
            matched = df[df["code"] == code]
            if matched.empty or qty <= 0:
                continue
            prod = matched.iloc[0]
            unit_price = int(prod["upd_price"]) if use_upd else int(prod["price"])
            line_total = unit_price * int(qty)
            total_sum += line_total
            cart_rows.append(
                {
                    "ကုဒ်": prod["code"],
                    "ပစ္စည်းအမည်": prod["name"],
                    "ယူနစ်": prod["unit"],
                    "ဈေးနှုန်း (ကျပ်)": unit_price,
                    "အရေအတွက်": int(qty),
                    "သင့်ငွေ (ကျပ်)": line_total,
                }
            )

        if cart_rows:
            st.dataframe(pd.DataFrame(cart_rows), use_container_width=True, hide_index=True)
            st.markdown(f"### 💰 စုစုပေါင်း သင့်ငွေ - **{format_mmk(total_sum)}**")

            if st.button("🗑️ Order စာရင်း ရှင်းလင်းမည်"):
                st.session_state.cart = {}
                st.rerun()

            st.divider()
            st.markdown("#### 📋 Subdealer အချက်အလက် (အမည်၊ နေရပ်၊ ဖုန်းနံပါတ်) ဖြည့်ပြီး Order ပို့ရန်")
            st.caption("(* ပါဝင်သော အချက်အလက်များကို ပြည့်စုံစွာ ဖြည့်သွင်းရန် လိုအပ်ပါသည်။)")
            with st.form("submit_order_form"):
                s1, s2, s3 = st.columns(3)
                subdealer_name = s1.text_input(
                    "Subdealer အမည် / ဆိုင်အမည် *",
                    placeholder="ဥပမာ - ကိုမောင်မောင် (ရွှေစပါး ဆိုင်)",
                )
                subdealer_address = s2.text_input(
                    "နေရပ် (ကျေးရွာ / ရပ်ကွက် / မြို့နယ်) *",
                    placeholder="ဥပမာ - ရွာထောင်ရွာ၊ ရေဦးမြို့နယ်",
                )
                phone_no = s3.text_input(
                    "ဖုန်းနံပါတ် *",
                    placeholder="ဥပမာ - 09xxxxxxxxx",
                )
                remark_txt = st.text_input("အခြား မှာကြားလိုသော မှတ်ချက် (မဖြစ်မနေမဟုတ်ပါ)")

                order_submitted = st.form_submit_button("✅ Order အတည်ပြု တင်မည်", type="primary")
                if order_submitted:
                    missing_fields = []
                    if not subdealer_name.strip():
                        missing_fields.append("Subdealer အမည် / ဆိုင်အမည်")
                    if not subdealer_address.strip():
                        missing_fields.append("နေရပ်")
                    if not phone_no.strip():
                        missing_fields.append("ဖုန်းနံပါတ်")

                    if missing_fields:
                        st.error(
                            "ကျေးဇူးပြု၍ အောက်ပါအချက်အလက်များကို ပြည့်စုံစွာ ဖြည့်သွင်းပါ - "
                            + "၊ ".join(missing_fields)
                        )
                    else:
                        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        order_id = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"
                        summary_parts = [
                            f"{r['ပစ္စည်းအမည်']} ({r['အရေအတွက်']} x {r['ဈေးနှုန်း (ကျပ်)']:,})"
                            for r in cart_rows
                        ]
                        new_order = pd.DataFrame(
                            [
                                {
                                    "order_id": order_id,
                                    "order_time": now_str,
                                    "subdealer_name": subdealer_name.strip(),
                                    "address": subdealer_address.strip(),
                                    "phone": phone_no.strip(),
                                    "items_summary": " | ".join(summary_parts),
                                    "total_amount": int(total_sum),
                                    "status": "အသစ်ဝင်",
                                    "remark": remark_txt.strip(),
                                }
                            ]
                        )
                        updated_orders = pd.concat([new_order, orders_df], ignore_index=True)
                        save_orders(updated_orders)
                        st.session_state.cart = {}
                        st.success(
                            f"Order တင်ပြီးပါပြီ။ Order Code: **{order_id}** | Subdealer: **{subdealer_name.strip()}** ({subdealer_address.strip()} | {phone_no.strip()})"
                        )
                        st.rerun()

# 3. Owner Orders View Tab
with tab_orders:
    st.subheader("📥 Subdealer များ တင်ထားသော Order စာရင်းများ")
    st.caption("ဘယ် Subdealer က ဘယ်နေရပ်ကနေ ဘယ်ဖုန်းနံပါတ်နဲ့ Order တင်ထားတယ်ဆိုတာကို အသေးစိတ် ကြည့်ရှုနိုင်ပြီး ရှာဖွေစစ်ထုတ်နိုင်ပါသည်။")

    if orders_df.empty:
        st.info("လောလောဆယ် ဝင်လာသော Order မရှိသေးပါ။")
    else:
        f_col1, f_col2 = st.columns([1.5, 2.5])
        status_filter = f_col1.selectbox("Order အခြေအနေအလိုက် စစ်ထုတ်ရန်", ["အားလုံး"] + ORDER_STATUSES)
        subdealer_search = f_col2.text_input(
            "Subdealer အမည် / နေရပ် / ဖုန်းနံပါတ် ရှာရန်",
            placeholder="ဥပမာ - ရေဦး၊ ကိုမောင်မောင်၊ 09...",
        ).strip().lower()

        view_orders = orders_df.copy()
        if status_filter != "အားလုံး":
            view_orders = view_orders[view_orders["status"] == status_filter]
        if subdealer_search:
            omask = (
                view_orders["subdealer_name"].str.lower().str.contains(subdealer_search, na=False)
                | view_orders["address"].str.lower().str.contains(subdealer_search, na=False)
                | view_orders["phone"].str.lower().str.contains(subdealer_search, na=False)
                | view_orders["order_id"].str.lower().str.contains(subdealer_search, na=False)
            )
            view_orders = view_orders[omask]

        st.dataframe(
            view_orders.rename(
                columns={
                    "order_id": "Order ကုဒ်",
                    "order_time": "တင်သည့်အချိန်",
                    "subdealer_name": "Subdealer အမည်/ဆိုင်",
                    "address": "နေရပ်",
                    "phone": "ဖုန်းနံပါတ်",
                    "items_summary": "မှာယူသော ပစ္စည်းစာရင်း",
                    "total_amount": "စုစုပေါင်းငွေ (ကျပ်)",
                    "status": "အခြေအနေ",
                    "remark": "မှတ်ချက်",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

        csv_bytes = orders_df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
        st.download_button(
            label="📥 Order စာရင်းအားလုံး CSV/Excel ဖိုင်ဖြင့် ထုတ်ယူရန်",
            data=csv_bytes,
            file_name="shwelaltaw_orders.csv",
            mime="text/csv",
        )

        st.divider()
        st.markdown("#### 🔄 Order အခြေအနေ (Status) ပြောင်းလဲရန်")
        order_ids = orders_df["order_id"].tolist()
        selected_oid = st.selectbox("ပြင်ဆင်လိုသော Order ကုဒ် ရွေးပါ", order_ids)
        selected_row = orders_df[orders_df["order_id"] == selected_oid].iloc[0]
        st.info(
            f"**Subdealer:** {selected_row['subdealer_name']} | **နေရပ်:** {selected_row['address']} | **ဖုန်း:** {selected_row['phone']}"
        )
        current_status = selected_row["status"]
        new_status_val = st.selectbox(
            "အခြေအနေအသစ် ရွေးပါ",
            ORDER_STATUSES,
            index=ORDER_STATUSES.index(current_status) if current_status in ORDER_STATUSES else 0,
        )
        if st.button("Order အခြေအနေ သိမ်းမည်"):
            orders_df.loc[orders_df["order_id"] == selected_oid, "status"] = new_status_val
            save_orders(orders_df)
            st.success(f"{selected_oid} ၏ အခြေအနေကို '{new_status_val}' သို့ ပြောင်းလဲပြီးပါပြီ။")
            st.rerun()

# 4. Manage Products & Prices Tab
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
    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "code": "ကုဒ်",
            "name": "ပစ္စည်းအမည်",
            "category": st.column_config.SelectboxColumn("အမျိုးအစား", options=CATEGORIES, required=True),
            "unit": "ယူနစ်",
            "price": st.column_config.NumberColumn("မူလဈေး (ကျပ်)", format="%d"),
            "upd_price": st.column_config.NumberColumn("UPD ဈေး (ကျပ်)", format="%d"),
            "stock_status": st.column_config.SelectboxColumn(
                "အခြေအနေ", options=["ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"]
            ),
            "image_file": "ပုံဖိုင်အမည်",
            "note": "မှတ်ချက်",
        },
    )

    if st.button("ပြင်ဆင်ချက်များ သိမ်းမည်", type="primary"):
        save_data(edited_df)
        st.success("ဈေးနှုန်းနှင့် ပစ္စည်းစာရင်းများကို သိမ်းဆည်းပြီးပါပြီ။")
        st.rerun()

# Brand Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #555555; font-size: 0.92rem;'><b>ရွှေလယ်တော</b></div>",
    unsafe_allow_html=True,
)
