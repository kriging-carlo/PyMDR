from __future__ import annotations

import streamlit as st


st.set_page_config(
    page_title="PyMDR Tool v1.0",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root { --blue:#405e91; --blue-soft:#eaf0fa; --ink:#263348; --muted:#68778e; }
    .stApp { background:#f4f6fb; color:var(--ink); }
    .block-container { max-width:1700px; padding-top:1rem; padding-bottom:5rem; }
    .hero { background:linear-gradient(115deg,#304975,#5274a9); color:white; padding:20px 26px;
            border-radius:12px; margin-bottom:14px; }
    .hero h1 { color:white; margin:0; font-size:2rem; }
    .hero p { color:#e3eafa; margin:.35rem 0 0; }
    .section-title { color:var(--blue); font-size:1.05rem; font-weight:700; border-bottom:1px solid #dce3ef;
                     padding:10px 0 6px; margin-top:8px; }
    .table-head { color:#68778e; font-size:.72rem; text-transform:uppercase; font-weight:700; }
    .row-label { background:#f7f9fd; border:1px solid #e7ecf5; border-radius:8px; padding:8px 10px;
                 min-height:40px; margin:2px 0 5px; display:flex; align-items:center; }
    .code-label { color:#68778e; }
    .result-card { border:1px solid #dce3ef; background:white; border-radius:9px; padding:12px; margin:8px 0; }
    .result-card h4 { margin:0; font-size:.95rem; }
    .formula { color:#68778e; font-size:.78rem; }
    .classification { background:#f1f5fc; border-left:3px solid #8198bd; border-radius:0 6px 6px 0;
                      padding:7px 9px; margin-top:8px; font-size:.84rem; }
    .threshold { color:#68778e; font-size:.76rem; line-height:1.55; margin-top:7px; }
    .measured { display:inline-block; background:#eaf0fa; color:#435d88; padding:5px 8px; border-radius:6px;
                font-size:.72rem; margin:2px; }
    [data-testid="stVerticalBlockBorderWrapper"] { background:white; border-color:#dce3ef; }
    </style>
    <div class="hero"><h1>PyMDR Tool <span style="color:#c8d7ef">v1.0</span></h1>
    <p>PAH source identification using molecular diagnostic ratios</p></div>
    """,
    unsafe_allow_html=True,
)

PRIORITY = [
    (1, "NAP", "Naphthalene"), (2, "ACY", "Acenaphthylene"),
    (3, "ACE", "Acenaphthene"), (4, "FLU", "Fluorene"),
    (5, "PHE", "Phenanthrene"), (6, "ANT", "Anthracene"),
    (7, "FLT", "Fluoranthene"), (8, "PYR", "Pyrene"),
    (9, "BaA", "Benzo[a]anthracene"), (10, "CHR", "Chrysene"),
    (11, "BbF", "Benzo[b]fluoranthene"), (12, "BkF", "Benzo[k]fluoranthene"),
    (13, "BaP", "Benzo[a]pyrene"), (14, "IPY", "Indeno[1,2,3-cd]pyrene"),
    (15, "DahA", "Dibenzo[a,h]anthracene"), (16, "BPE", "Benzo[g,h,i]perylene"),
]
ADDITIONAL = [(17, "BeP", "Benzo(e)pyrene"), (18, "COR", "Coronene")]
ALKYLATED = [
    (19, "RET", "Retene"), (20, "MPHE", "Methylphenanthrenes"),
    (21, "1-MPHE", "1-Methylphenanthrene"), (22, "2-MPHE", "2-Methylphenanthrene"),
    (23, "3-MPHE", "3-Methylphenanthrene"), (24, "9-MPHE", "9-Methylphenanthrene"),
    (25, "C2-PHE", "C2-alkyl phenanthrenes (dimethylphenanthrene homologues)"),
    (26, "C3-PHE", "C3-alkyl phenanthrenes (trimethylphenanthrene homologues)"),
]
SULPHUR = [
    (27, "DBT", "Dibenzothiophene"),
    (28, "C2-DBT", "C2-alkyl dibenzothiophenes (dimethyldibenzothiophene homologues)"),
    (29, "C3-DBT", "C3-alkyl dibenzothiophenes (trimethyldibenzothiophene homologues)"),
]
HOMOLOGUES = [
    (30, "NAPs", "Naphthalene series", 2), (31, "PHEs", "Phenanthrene series", 3),
    (32, "DBTs", "Dibenzothiophene series", 3), (33, "FLTs", "Fluoranthene series", 4),
    (34, "PYRs", "Pyrene series", 4),
]

GROUPS = [
    ("USEPA 16 – Parent PAHs", PRIORITY),
    ("Additional Parent PAHs", ADDITIONAL),
    ("Alkylated PAHs", ALKYLATED),
    ("Sulphur Containing PAHs", SULPHUR),
    ("Parent and Alkylated Homologues", HOMOLOGUES),
]
FILTERS = ["All"] + [title for title, _ in GROUPS] + ["Other PAH Groups"]
PAH_CODES = [code for _, code, _ in PRIORITY + ADDITIONAL + ALKYLATED]
LMW_CODES = ["NAP", "ACY", "ACE", "FLU", "PHE", "ANT"]
HMW_CODES = ["FLT", "PYR", "BaA", "CHR", "BbF", "BkF", "BaP", "IPY", "DahA", "BPE"]
COMB_CODES = ["FLT", "PYR", "BaA", "CHR", "BbF", "BkF", "BaP", "IPY", "DahA"]

st.session_state.setdefault("entered_values", {})
st.session_state.setdefault("show_results", False)


def save_value(code: str) -> None:
    st.session_state.entered_values[code] = st.session_state.get(f"input_{code}", "")


def clear_values() -> None:
    st.session_state.entered_values = {}
    st.session_state.show_results = False
    for _, code, _ in PRIORITY + ADDITIONAL + ALKYLATED + SULPHUR:
        if f"input_{code}" in st.session_state:
            st.session_state[f"input_{code}"] = ""
    for _, code, _, _ in HOMOLOGUES:
        if f"input_{code}" in st.session_state:
            st.session_state[f"input_{code}"] = ""


def show_results() -> None:
    st.session_state.show_results = True


def read_values() -> tuple[dict[str, float], list[str], list[str]]:
    values: dict[str, float] = {}
    entered: list[str] = []
    errors: list[str] = []
    all_codes = [code for _, code, _ in PRIORITY + ADDITIONAL + ALKYLATED + SULPHUR]
    all_codes += [code for _, code, _, _ in HOMOLOGUES]
    for code in all_codes:
        raw = str(st.session_state.entered_values.get(code, "")).strip()
        if not raw:
            values[code] = 0.0
            continue
        try:
            value = float(raw)
            if value < 0:
                raise ValueError
            values[code] = value
            entered.append(code)
        except ValueError:
            errors.append(f"{code} must be a non-negative number.")
    return values, entered, errors


def total(values: dict[str, float], codes: list[str]) -> float:
    return sum(values.get(code, 0.0) for code in codes)


RATIOS = [
    ("Anthracene isomer ratio", "ANT / (ANT + PHE)", ["ANT", "PHE"], lambda v: v["ANT"] / (v["ANT"] + v["PHE"]), lambda x: "Petrogenic (< 0.10)" if x < .10 else "Pyrogenic (> 0.10)" if x > .10 else "At threshold (0.10)", "< 0.10: Petrogenic (unburned petroleum / fossil fuels)<br>> 0.10: Pyrogenic (combustion processes)"),
    ("Fluoranthene isomer ratio", "FLT / (FLT + PYR)", ["FLT", "PYR"], lambda v: v["FLT"] / (v["FLT"] + v["PYR"]), lambda x: "Petrogenic (< 0.40)" if x < .40 else "Liquid fossil fuel combustion (0.40–0.50)" if x <= .50 else "Grass, wood, or coal combustion (> 0.50)", "< 0.40: Petrogenic<br>0.40–0.50: Liquid fossil fuel combustion<br>> 0.50: Grass, wood, or coal combustion"),
    ("Benzo[a]anthracene ratio", "BaA / (BaA + CHR)", ["BaA", "CHR"], lambda v: v["BaA"] / (v["BaA"] + v["CHR"]), lambda x: "Petrogenic (< 0.20)" if x < .20 else "Mixed petrogenic and combustion (0.20–0.35)" if x <= .35 else "Pyrogenic, high-temperature combustion (> 0.35)", "< 0.20: Petrogenic<br>0.20–0.35: Mixed petrogenic and combustion<br>> 0.35: Pyrogenic"),
    ("Indeno[1,2,3-cd]pyrene ratio", "IPY / (IPY + BPE)", ["IPY", "BPE"], lambda v: v["IPY"] / (v["IPY"] + v["BPE"]), lambda x: "Petrogenic (< 0.20)" if x < .20 else "Liquid fossil fuel / vehicular emissions (0.20–0.50)" if x <= .50 else "Grass, wood, or coal combustion (> 0.50)", "< 0.20: Petrogenic<br>0.20–0.50: Liquid fossil fuel combustion<br>> 0.50: Grass, wood, or coal combustion"),
    ("Benzofluoranthene ratio", "BbF / BkF", ["BbF", "BkF"], lambda v: v["BbF"] / v["BkF"], lambda x: "; ".join((["Motor vehicle exhaust (1.1–1.5)"] if 1.1 <= x <= 1.5 else []) + (["Aluminum smelter (2.5–2.9)"] if 2.5 <= x <= 2.9 else []) + (["Diesel marker (> 0.50; matrix-dependent)"] if x > .5 else [])) or "No listed marker range matched", "1.1–1.5: Motor vehicle exhaust<br>2.5–2.9: Aluminum smelter emissions<br>> 0.50: Diesel marker (matrix-dependent)"),
    ("Phenanthrene / anthracene", "PHE / ANT", ["PHE", "ANT"], lambda v: v["PHE"] / v["ANT"], lambda x: "Petrogenic dominance (> 15)" if x > 15 else "Petrogenic indication (> 10)" if x > 10 else "Pyrogenic dominance (< 10)", "> 10 (or > 15): Petrogenic dominance<br>< 10: Pyrogenic dominance"),
    ("Fluoranthene / pyrene", "FLT / PYR", ["FLT", "PYR"], lambda v: v["FLT"] / v["PYR"], lambda x: "Petrogenic origin (< 1.0)" if x < 1 else "Pyrogenic origin (> 1.0)" if x > 1 else "At threshold (1.0)", "< 1.0: Petrogenic origin<br>> 1.0: Pyrogenic origin"),
    ("Chrysene / benzo[a]anthracene", "CHR / BaA", ["CHR", "BaA"], lambda v: v["CHR"] / v["BaA"], lambda x: "Petrogenic origin (> 1.0)" if x > 1 else "Pyrogenic origin (< 1.0)" if x < 1 else "At threshold (1.0)", "> 1.0: Petrogenic origin<br>< 1.0: Pyrogenic origin"),
    ("Traffic emission ratio", "BaP / BPE", ["BaP", "BPE"], lambda v: v["BaP"] / v["BPE"], lambda x: "Non-traffic / stationary, industrial, or coal (< 0.60)" if x < .60 else "Traffic / motor vehicle emissions (> 0.60)" if x > .60 else "At threshold (0.60)", "< 0.60: Non-traffic emissions<br>> 0.60: Traffic / motor vehicle emissions"),
    ("Diesel vs. gasoline ratio", "PYR / BaP", ["PYR", "BaP"], lambda v: v["PYR"] / v["BaP"], lambda x: "Gasoline exhaust indication (< 1.0)" if x < 1 else "Near the approximate diesel marker (~10)" if abs(x - 10) <= .5 else "No listed threshold matched", "~ 10: Diesel engine exhaust<br>< 1.0: Gasoline engine exhaust"),
    ("BPE / BaP exhaust ratio", "BPE / BaP", ["BPE", "BaP"], lambda v: v["BPE"] / v["BaP"], lambda x: "Diesel exhaust marker (1.2–2.2)" if 1.2 <= x <= 2.2 else "Gasoline exhaust marker (2.5–3.3)" if 2.5 <= x <= 3.3 else "No listed marker range matched", "1.2–2.2: Diesel exhaust<br>2.5–3.3: Gasoline exhaust"),
    ("Coronene traffic marker", "COR / BPE", ["COR", "BPE"], lambda v: v["COR"] / v["BPE"], lambda x: "Elevated; gasoline vehicle marker (> 0.4)" if x > .4 else "Low; diesel or stationary combustion indication", "Elevated (> 0.4–1.0): Gasoline vehicle exhaust<br>Low: Diesel or stationary combustion"),
    ("Coniferous biomass marker", "RET / (RET + CHR)", ["RET", "CHR"], lambda v: v["RET"] / (v["RET"] + v["CHR"]), lambda x: "Coniferous / softwood combustion marker (> 0.50)" if x > .5 else "Low retene; fossil fuel combustion indication", "> 0.50: Coniferous / softwood combustion<br>Low / ~ 0: Fossil fuel combustion"),
    ("Photochemical aging ratio", "BeP / (BeP + BaP)", ["BeP", "BaP"], lambda v: v["BeP"] / (v["BeP"] + v["BaP"]), lambda x: "Fresh combustion indication (near 0.50)" if abs(x - .5) <= .02 else "Aged / photodegraded aerosols (> 0.50)" if x > .5 else "Below supplied aging threshold", "≈ 0.50: Fresh combustion emissions<br>> 0.50: Aged / photodegraded aerosols"),
    ("Ring-number ratio", "LMW / HMW", LMW_CODES + HMW_CODES, lambda v: total(v, LMW_CODES) / total(v, HMW_CODES), lambda x: "Petrogenic dominance (> 1.0)" if x > 1 else "Pyrogenic dominance (< 1.0)" if x < 1 else "At threshold (1.0)", "> 1.0: Petrogenic dominance (2–3 rings)<br>< 1.0: Pyrogenic dominance (4–6 rings)"),
    ("Combustion PAH fraction", "ΣCOMB / ΣPAHs", PAH_CODES, lambda v: total(v, COMB_CODES) / total(v, PAH_CODES), lambda x: "Petrogenic (< 0.30)" if x < .30 else "Mixed sources (0.30–0.70)" if x <= .70 else "High-temperature combustion (> 0.70)", "< 0.30: Petrogenic<br>0.30–0.70: Mixed sources<br>> 0.70: High-temperature combustion (9 non-alkylated 4–6 ring PAHs)"),
]

THRESHOLD_ROWS = [
    (35, "LMW", "LMW PAHs", LMW_CODES),
    (36, "HMW", "HMW PAHs", HMW_CODES),
    (37, "COMB", "Combustion associated PAHs", COMB_CODES),
    (38, "ΣPAHs", "Sum of PAHs concentrations", PAH_CODES),
    (39, "ΣCOMB", "Sum of combustion associated PAHs", COMB_CODES),
]

toolbar = st.columns([1.45, 1.2, 1.0])
with toolbar[0]:
    selected_filter = st.radio("Compound category", FILTERS, horizontal=True, label_visibility="collapsed")
with toolbar[1]:
    search = st.text_input("Find compound", placeholder="Search name or short form", label_visibility="collapsed")
with toolbar[2]:
    unit = st.selectbox("Concentration unit", ["mg/kg", "mg/L"], label_visibility="collapsed")

input_panel, result_panel = st.columns([1.8, 1], gap="medium")

with input_panel:
    with st.container(border=True):
        st.subheader("Sample concentrations")
        st.caption("Enter measured concentrations. Blank values count as 0; ratios appear only when their required inputs have been entered.")

        for title, items in GROUPS:
            if selected_filter not in ("All", title):
                continue
            visible = [item for item in items if not search or search.lower() in f"{item[1]} {item[2]}".lower()]
            if not visible:
                continue
            st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
            heads = st.columns([.08, .44, .16, .32], gap="small")
            for column, label in zip(heads, ["No." if title != "Parent and Alkylated Homologues" else "Rings", "PAH name", "Short form", "Concentration"]):
                column.markdown(f'<div class="table-head">{label}</div>', unsafe_allow_html=True)
            for item in visible:
                number, code, name = item[:3]
                columns = st.columns([.08, .44, .16, .32], gap="small", vertical_alignment="center")
                columns[0].markdown(f'<div class="row-label">{number}</div>', unsafe_allow_html=True)
                columns[1].markdown(f'<div class="row-label">{name}</div>', unsafe_allow_html=True)
                columns[2].markdown(f'<div class="row-label code-label">{code}</div>', unsafe_allow_html=True)
                columns[3].text_input(
                    f"{name} concentration", placeholder="Enter value", label_visibility="collapsed",
                    key=f"input_{code}", value=st.session_state.entered_values.get(code, ""),
                    on_change=save_value, args=(code,),
                )

        if selected_filter in ("All", "Other PAH Groups"):
            st.markdown('<div class="section-title">Other PAH Groups</div>', unsafe_allow_html=True)
            values, entered_codes, errors = read_values()
            derived = [
                (30, "NAPs", "Naphthalene series", ["NAPs"]),
                (31, "PHEs", "Phenanthrene series", ["PHEs"]),
                (32, "DBTs", "Dibenzothiophene series", ["DBTs"]),
                (33, "FLTs", "Fluoranthene series", ["FLTs"]),
                (34, "PYRs", "Pyrene series", ["PYRs"]),
            ] + THRESHOLD_ROWS
            for number, code, name, codes in derived:
                matches = not search or search.lower() in f"{name} {code}".lower()
                if not matches:
                    continue
                row = st.columns([.08, .44, .16, .32], gap="small", vertical_alignment="center")
                row[0].markdown(f'<div class="row-label">{number}</div>', unsafe_allow_html=True)
                row[1].markdown(f'<div class="row-label">{name}</div>', unsafe_allow_html=True)
                row[2].markdown(f'<div class="row-label code-label">{code}</div>', unsafe_allow_html=True)
                is_complete = all(code in entered_codes for code in codes)
                result = f"{total(values, codes):.4g} {unit}" if is_complete and not errors else "Enter all required values"
                row[3].markdown(f'<div class="row-label">{result}</div>', unsafe_allow_html=True)

        buttons = st.columns([1, 1, 5])
        buttons[0].button("Show Results", type="primary", on_click=show_results, use_container_width=True)
        buttons[1].button("Clear values", on_click=clear_values, use_container_width=True)

with result_panel:
    with st.container(border=True):
        st.subheader("Diagnostic results")
        if not st.session_state.show_results:
            st.caption("Enter values, then select Show Results")
            st.info("Calculated ratios and source interpretations will appear here.")
        else:
            values, entered_codes, errors = read_values()
            if errors:
                for error in errors:
                    st.error(error)
            elif len(entered_codes) < 2:
                st.warning("Enter at least two measured values to calculate ratios.")
            else:
                st.caption(f"{len(entered_codes)} measured values · {unit}")
                for code in entered_codes:
                    compound = next((name for _, candidate, name in PRIORITY + ADDITIONAL + ALKYLATED + SULPHUR if candidate == code), code)
                    st.markdown(f'<span class="measured">{compound} ({code}): {values[code]:.4g} {unit}</span>', unsafe_allow_html=True)
                count = 0
                for name, formula, required, calculate, interpret, guide in RATIOS:
                    if not all(code in entered_codes for code in required):
                        continue
                    try:
                        value = calculate(values)
                    except ZeroDivisionError:
                        continue
                    if value is None or value != value:
                        continue
                    count += 1
                    st.markdown(
                        f'<div class="result-card"><h4>{name}<span style="float:right">{value:.4g}</span></h4>'
                        f'<div class="formula">{formula}</div><div class="classification">{interpret(value)}</div>'
                        f'<div class="threshold"><b>Threshold guide</b><br>{guide}</div></div>',
                        unsafe_allow_html=True,
                    )
                if count == 0:
                    st.info("No listed ratio can be calculated yet. Check that the selected compounds form a listed ratio and that its denominator is greater than zero.")
        st.caption("Ratios are dimensionless. Interpretations are screening guides; consider matrix effects and other evidence.")
