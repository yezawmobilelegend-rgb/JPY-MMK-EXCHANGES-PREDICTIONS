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

CATEGORIES = [
    "ပေါင်းသတ်ဆေးများ",
    "ပိုးသတ်ဆေးများ",
    "မှိုနှင့်ဘတ်တီးရီးယားသတ်ဆေးများ",
    "အားဆေးများ",
    "ဓာတ်မြေဩဇာများ",
]

ORDER_STATUSES = ["အသစ်ဝင်", "အတည်ပြုပြီး", "ပို့ပြီး", "ပယ်ဖျက်"]


def load_logo_image() -> Image.Image:
    for filename in ["logo.jpg", "logo.png", "669_2.jpg", "669.jpg"]:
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
logo_b64 = image_to_base64(logo_img)

st.set_page_config(
    page_title="ရွှေလယ်တော",
    page_icon=logo_img,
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
            "image_file": "",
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
            "image_file": "",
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
            "image_file": "",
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
            "image_file": "",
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
            "image_file": "",
            "note": "စပါးနှင့် သီးနှံမျိုးစုံ ကြီးထွားမှုအတွက်",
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
    cols = ["order_id", "order_time", "subdealer_name", "address", "phone", "items_summary", "total_amount", "status", "remark"]
    if not os.path.exists(ORDERS_FILE):
        return pd.DataFrame(columns=cols)
    odf = pd.read_csv(ORDERS_FILE, encoding="utf-8-sig")
    for c in cols:
        if c not in odf.columns:
            odf[c] = "" if c != "total_amount" else 0
        elif c != "total_amount":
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
            st.image(Image.open(path), use_container_width=True)
            return
        except Exception:
            pass
    st.info("ပုံမရှိသေးပါ")


if "cart" not in st.session_state:
    st.session_state.cart = {}


def add_to_cart(code: str, qty: int = 1):
    st.session_state.cart[code] = st.session_state.cart.get(code, 0) + int(qty)


st.markdown(
    f"""
    <div class="slt-hero-card">
        <img src="data:image/png;base64,{logo_b64}" class="slt-hero-logo" alt="ရွှေလယ်တော">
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

st.sidebar.markdown('<div class="slt-sidebar-brand">', unsafe_allow_html=True)
st.sidebar.image(logo_img, width=130)
st.sidebar.markdown('<div class="slt-sidebar-name">ရွှေလယ်တော</div></div>', unsafe_allow_html=True)
st.sidebar.markdown("---")
search_query = st.sidebar.text_input("ပစ္စည်းအမည် သို့မဟုတ် ကုဒ် ရှာရန်", "").strip().lower()
selected_category = st.sidebar.selectbox("ပစ္စည်းအမျိုးအစား", ["အားလုံး"] + CATEGORIES)
selected_status = st.sidebar.selectbox("ရရှိနိုင်မှု အခြေအနေ", ["အားလုံး", "ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"])

cart_count = sum(st.session_state.cart.values())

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

tab_catalog, tab_cart, tab_orders, tab_manage = st.tabs(
    [
        "📦 ပစ္စည်းစာရင်းနှင့် ဈေးနှုန်း",
        f"🛒 Order တင်ရန် ({cart_count})",
        f"📥 ဝင်လာသော Order များ ({len(orders_df)})",
        "✏️ ပစ္စည်းနှင့် ဈေးနှုန်း ပြင်ရန်",
    ]
)

with tab_catalog:
    if filtered_df.empty:
        st.warning("ကိုက်ညီသော ပစ္စည်းမတွေ့ရှိပါ။")
    else:
        for cat_name in CATEGORIES:
            cat_items = filtered_df[filtered_df["category"] == cat_name]
            if cat_items.empty:
                continue
            st.subheader(f"🌿 {cat_name} ({len(cat_items)} မျိုး)")
            cols = st.columns(3)
            for idx, (_, item) in enumerate(cat_items.iterrows()):
                with cols[idx % 3]:
                    with st.container(border=True):
                        render_product_image(item["image_file"])
                        st.markdown(f"**{item['name']}**")
                        st.caption(f"ကုဒ်: `{item['code']}` | ယူနစ်: {item['unit']}")
                        c1, c2 = st.columns(2)
                        c1.metric("မူလဈေး", format_mmk(int(item["price"])))
                        c2.metric("UPD ဈေး", format_mmk(int(item["upd_price"])))
                        st.write(f"**အခြေအနေ:** {item['stock_status']}")
                        if item["note"]:
                            st.write(f"**မှတ်ချက်:** {item['note']}")
                        qty_val = st.number_input("အရေအတွက်", min_value=1, value=1, step=1, key=f"q_{item['code']}_{idx}")
                        if st.button("➕ Order ထည့်မည်", key=f"b_{item['code']}_{idx}", use_container_width=True):
                            add_to_cart(item["code"], qty_val)
                            st.rerun()

with tab_cart:
    st.subheader("🛒 Subdealer Order တင်ရန်")
    if not st.session_state.cart:
        st.info("ပစ္စည်းမရွေးရသေးပါ။")
    else:
        cart_rows = []
        total_sum = 0
        for code, qty in list(st.session_state.cart.items()):
            matched = df[df["code"] == code]
            if matched.empty or qty <= 0:
                continue
            prod = matched.iloc[0]
            unit_price = int(prod["upd_price"])
            line_total = unit_price * int(qty)
            total_sum += line_total
            cart_rows.append({
                "ကုဒ်": prod["code"],
                "ပစ္စည်းအမည်": prod["name"],
                "ယူနစ်": prod["unit"],
                "UPD ဈေး (ကျပ်)": unit_price,
                "အရေအတွက်": int(qty),
                "သင့်ငွေ (ကျပ်)": line_total,
            })
        st.dataframe(pd.DataFrame(cart_rows), use_container_width=True, hide_index=True)
        st.markdown(f"### စုစုပေါင်း: **{format_mmk(total_sum)}**")

        with st.form("order_form"):
            s1, s2, s3 = st.columns(3)
            sub_name = s1.text_input("Subdealer အမည် / ဆိုင်အမည် *")
            sub_addr = s2.text_input("နေရပ် *")
            sub_phone = s3.text_input("ဖုန်းနံပါတ် *")
            sub_remark = st.text_input("မှတ်ချက်")
            if st.form_submit_button("✅ Order တင်မည်", type="primary"):
                if not sub_name.strip() or not sub_addr.strip() or not sub_phone.strip():
                    st.error("အမည်၊ နေရပ် နှင့် ဖုန်းနံပါတ် ဖြည့်ပါ။")
                else:
                    now = datetime.now()
                    order_id = f"ORD-{now.strftime('%Y%m%d%H%M%S')}"
                    summary = " | ".join([f"{r['ပစ္စည်းအမည်']} ({r['အရေအတွက်']} x {r['UPD ဈေး (ကျပ်)']:,})" for r in cart_rows])
                    new_order = pd.DataFrame([{
                        "order_id": order_id,
                        "order_time": now.strftime("%Y-%m-%d %H:%M:%S"),
                        "subdealer_name": sub_name.strip(),
                        "address": sub_addr.strip(),
                        "phone": sub_phone.strip(),
                        "items_summary": summary,
                        "total_amount": int(total_sum),
                        "status": "အသစ်ဝင်",
                        "remark": sub_remark.strip(),
                    }])
                    save_orders(pd.concat([new_order, orders_df], ignore_index=True))
                    st.session_state.cart = {}
                    st.success(f"Order တင်ပြီးပါပြီ။ Code: {order_id}")
                    st.rerun()

with tab_orders:
    st.subheader("📥 ဝင်လာသော Order စာရင်းများ")
    if orders_df.empty:
        st.info("ဝင်လာသော Order မရှိသေးပါ။")
    else:
        st.dataframe(orders_df, use_container_width=True, hide_index=True)
        order_ids = orders_df["order_id"].tolist()
        sel_oid = st.selectbox("အခြေအနေပြောင်းရန် Order ကုဒ်", order_ids)
        new_st = st.selectbox("အခြေအနေ", ORDER_STATUSES)
        if st.button("သိမ်းမည်"):
            orders_df.loc[orders_df["order_id"] == sel_oid, "status"] = new_st
            save_orders(orders_df)
            st.rerun()

with tab_manage:
    st.subheader("➕ ပစ္စည်းအသစ် ထည့်သွင်းရန်")
    with st.form("add_prod", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        n_code = c1.text_input("ကုဒ် *")
        n_name = c2.text_input("ပစ္စည်းအမည် *")
        n_cat = c3.selectbox("အမျိုးအစား *", CATEGORIES)
        c4, c5, c6, c7 = st.columns(4)
        n_unit = c4.text_input("ယူနစ်")
        n_price = c5.number_input("မူလဈေး", min_value=0, step=500)
        n_upd = c6.number_input("UPD ဈေး", min_value=0, step=500)
        n_status = c7.selectbox("အခြေအနေ", ["ရနိုင်သည်", "လက်ကျန်နည်း", "ပစ္စည်းပြတ်"])
        n_note = st.text_input("မှတ်ချက်")
        n_img = st.file_uploader("ပုံတင်ရန်", type=["jpg", "jpeg", "png"])
        if st.form_submit_button("ထည့်မည်"):
            if n_code.strip() and n_name.strip():
                fname = ""
                if n_img is not None:
                    ext = os.path.splitext(n_img.name)[1].lower() or ".jpg"
                    fname = f"{n_code.strip()}{ext}"
                    with open(os.path.join(IMAGE_FOLDER, fname), "wb") as f:
                        f.write(n_img.getbuffer())
                row = pd.DataFrame([{
                    "code": n_code.strip(),
                    "name": n_name.strip(),
                    "category": n_cat,
                    "unit": n_unit.strip(),
                    "price": int(n_price),
                    "upd_price": int(n_upd),
                    "stock_status": n_status,
                    "image_file": fname,
                    "note": n_note.strip(),
                }])
                save_data(pd.concat([df, row], ignore_index=True))
                st.rerun()

    st.subheader("📝 ဈေးနှုန်းနှင့် ပစ္စည်းများ ပြင်ဆင်ရန်")
    edited = st.data_editor(df, use_container_width=True, num_rows="dynamic")
    if st.button("ပြင်ဆင်ချက်များ သိမ်းမည်", type="primary"):
        save_data(edited)
        st.rerun()
