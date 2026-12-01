from __future__ import annotations

import re
import streamlit as st

st.set_page_config(
    page_title="PyMDR Tool v1.0",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

SOURCE_HTML = r"""<!doctype html>
<html lang="en">

<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>PyMDR Tool v1.0 | PAH Source Diagnostic</title>
    <style>
        :root {
            --ink: #263348;
            --muted: #68778e;
            --line: #dce3ef;
            --paper: #f4f6fb;
            --accent: #405e91;
            --accent-soft: #eaf0fa;
            --white: #fff;
            --red: #a84646;
            --shadow: 0 10px 28px #30496d0a
        }

        * {
            box-sizing: border-box
        }

        body {
            margin: 0;
            background: var(--paper);
            color: var(--ink);
            font: 14px/1.45 Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif
        }

        header {
            background: linear-gradient(115deg, #304975, #5274a9);
            color: #fff;
            padding: 23px max(24px, calc((100% - 1440px)/2))
        }

        header .eyebrow {
            font-size: 10px;
            letter-spacing: .16em;
            text-transform: uppercase;
            color: #d5e0f4;
            font-weight: 700
        }

        h1 {
            font-size: 32px;
            line-height: 1.1;
            margin: 6px 0
        }

        header p {
            color: #e3eafa;
            margin: 6px 0 0
        }

        .toolbar {
            background: white;
            border-bottom: 1px solid var(--line);
            padding: 12px max(24px, calc((100% - 1440px)/2));
            display: flex;
            align-items: center;
            gap: 16px;
            flex-wrap: wrap
        }

        .filters {
            display: flex;
            gap: 5px;
            flex-wrap: wrap
        }

        .filters button {
            border: 0;
            background: transparent;
            color: #53637b;
            padding: 8px 11px;
            border-radius: 7px;
            cursor: pointer;
            font: 600 13px inherit
        }

        .filters button.active {
            background: var(--accent-soft);
            color: var(--accent)
        }

        .tools {
            display: flex;
            align-items: center;
            gap: 9px;
            margin-left: auto
        }

        .tools label {
            font-size: 12px;
            color: var(--muted);
            font-weight: 650
        }

        .tools select,
        .tools input {
            height: 36px;
            padding: 7px 10px;
            border: 1px solid var(--line);
            border-radius: 8px;
            background: #fff;
            color: var(--ink);
            font: inherit
        }

        .tools input {
            width: min(260px, 45vw)
        }

        main {
            max-width: 1500px;
            margin: 16px auto 70px;
            padding: 0 18px;
            display: grid;
            grid-template-columns: minmax(0, 1.8fr) minmax(340px, .85fr);
            gap: 14px;
            align-items: start
        }

        .panel {
            background: white;
            border: 1px solid var(--line);
            border-radius: 12px;
            box-shadow: var(--shadow);
            overflow: hidden
        }

        .panel-head {
            padding: 15px 17px 10px
        }

        .panel-head h2 {
            font-size: 18px;
            margin: 0
        }

        .panel-head p {
            font-size: 12px;
            color: var(--muted);
            margin: 4px 0 0
        }

        .groups {
            padding: 0 12px 12px
        }

        .group {
            border-top: 1px solid var(--line)
        }

        .group h3 {
            font-size: 13px;
            margin: 0;
            padding: 10px 5px 7px;
            color: var(--accent)
        }

        .table-wrap {
            overflow-x: auto
        }

        .data-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0 4px;
            min-width: 480px
        }

        .data-table th {
            text-align: left;
            font-size: 10px;
            text-transform: uppercase;
            letter-spacing: .08em;
            color: var(--muted);
            font-weight: 700;
            padding: 0 9px 4px
        }

        .data-table td {
            background: #f7f9fd;
            padding: 6px 9px;
            border-top: 1px solid #edf0f6;
            border-bottom: 1px solid #edf0f6
        }

        .data-table tr td:first-child {
            border-left: 1px solid #edf0f6;
            border-radius: 7px 0 0 7px;
            width: 36px;
            color: var(--muted)
        }

        .data-table tr td:last-child {
            border-right: 1px solid #edf0f6;
            border-radius: 0 7px 7px 0
        }

        .data-table tr[hidden],
        .group[hidden] {
            display: none
        }

        .compound-name {
            font-weight: 650
        }

        .short {
            color: var(--muted);
            font-size: 12px
        }

        .concentration {
            width: 100%;
            min-width: 95px;
            border: 1px solid var(--line);
            border-radius: 6px;
            padding: 7px 8px;
            font: inherit;
            color: var(--ink);
            background: white
        }

        .concentration:focus,
        .tools select:focus,
        .tools input:focus {
            outline: 2px solid #9db0d1;
            outline-offset: 1px
        }

        .result-panel {
            position: sticky;
            top: 12px;
            max-height: calc(100vh - 24px);
            display: flex;
            flex-direction: column
        }

        .results-head {
            padding: 15px 16px 11px;
            border-bottom: 1px solid var(--line)
        }

        .results-head h2 {
            font-size: 18px;
            margin: 0
        }

        .results-head p {
            color: var(--muted);
            font-size: 12px;
            margin: 4px 0 0
        }

        .result-content {
            padding: 12px;
            overflow: auto
        }

        .measured {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin-bottom: 10px
        }

        .measured span {
            border-radius: 6px;
            background: var(--accent-soft);
            color: #435d88;
            padding: 5px 7px;
            font-size: 11px
        }

        .cards {
            display: grid;
            gap: 9px
        }

        .result-card {
            border: 1px solid var(--line);
            border-radius: 9px;
            padding: 11px 12px;
            background: #fff
        }

        .result-top {
            display: flex;
            justify-content: space-between;
            gap: 10px
        }

        .result-top strong {
            font-size: 13px
        }

        .ratio {
            font-size: 11px;
            color: var(--muted);
            margin-top: 2px
        }

        .value {
            font-size: 17px;
            font-weight: 750;
            white-space: nowrap
        }

        .interp {
            font-size: 12px;
            padding: 7px 9px;
            background: #f1f5fc;
            border-left: 3px solid #8198bd;
            border-radius: 0 6px 6px 0;
            margin-top: 8px
        }

        .threshold-guide {
            font-size: 11px;
            line-height: 1.55;
            color: var(--muted);
            margin-top: 7px
        }

        .threshold-guide strong {
            color: var(--ink)
        }

        .empty {
            color: var(--muted);
            background: #f7f9fd;
            border: 1px dashed var(--line);
            border-radius: 8px;
            padding: 13px;
            font-size: 13px
        }

        .actionbar {
            position: fixed;
            z-index: 5;
            bottom: 0;
            left: 0;
            right: 0;
            background: #ffffffed;
            border-top: 1px solid var(--line);
            padding: 10px max(24px, calc((100% - 1440px)/2));
            display: flex;
            gap: 9px;
            backdrop-filter: blur(8px)
        }

        .btn {
            border: 0;
            border-radius: 8px;
            padding: 10px 15px;
            cursor: pointer;
            font: 650 13px inherit
        }

        .btn.primary {
            color: white;
            background: var(--accent)
        }

        .btn.secondary {
            color: var(--accent);
            background: var(--accent-soft)
        }

        .error {
            color: var(--red);
            font-size: 12px;
            padding: 0 16px 10px;
            min-height: 4px
        }

        .note {
            font-size: 11px;
            color: var(--muted);
            padding: 4px 14px 14px
        }

        .hidden {
            display: none !important
        }

        @media(max-width:950px) {
            main {
                grid-template-columns: 1fr
            }

            .result-panel {
                position: relative;
                top: auto;
                max-height: none
            }

            .result-content {
                max-height: 65vh
            }

            .tools {
                margin-left: 0
            }
        }

        @media(max-width:600px) {
            header {
                padding: 20px
            }

            .toolbar {
                padding: 10px 14px;
                gap: 8px
            }

            .tools {
                width: 100%;
                flex-wrap: wrap
            }

            .tools input {
                flex: 1;
                width: 130px
            }

            main {
                padding: 0 10px;
                margin-top: 10px
            }

            .panel-head {
                padding: 13px
            }

            .groups {
                padding: 0 8px 10px
            }

            .actionbar {
                padding: 9px 12px
            }
        }
    </style>
</head>

<body>
    <header>

        <h1>PyMDR Tool <span style="color:#c8d7ef">v1.0</span></h1>
        <p>PAH Source Identification Using Molecular Diagnostic Ratios</p>
    </header>
    <div class="toolbar">
        <div class="filters" role="group" aria-label="Filter compounds"><button class="active"
                data-filter="all">All</button><button data-filter="priority">USEPA 16 – Parent PAHs</button><button
                data-filter="additional">Other Parent PAHs</button><button data-filter="alkylated">Alkylated PAHs</button><button
                data-filter="sulphur">Sulphur Containing PAHs</button><button data-filter="homologues">Parent and Alkylated Homologues</button></div>
        <div class="tools"><label for="unit">Unit</label><select id="unit">
                <option>mg/kg</option>
                <option>mg/L</option>
            </select><label for="search">Find compound</label><input id="search" type="search"
                placeholder="Search name or short form"></div>
    </div>
    <main>
        <section class="panel" aria-labelledby="input-title">
            <div class="panel-head">
                <h2 id="input-title">Sample concentrations</h2>
                <p>Enter measured concentrations. Blank fields count as 0; ratios appear only when their required inputs have been entered.</p>
            </div>
            <div class="groups" id="groups"></div>
            <div class="error" id="error" role="alert"></div>
        </section>
        <aside class="panel result-panel" aria-labelledby="result-title">
            <div class="results-head">
                <h2 id="result-title">Diagnostic results</h2>
                <p id="resultStatus">Enter values, then select Show Results</p>
            </div>
            <div class="result-content">
                <div class="measured" id="measured"></div>
                <div class="cards" id="results">
                    <div class="empty">Your calculated ratios and source interpretations will appear here.</div>
                </div>
            </div>
            <p class="note">Ratios are dimensionless. Interpretations are screening guides; consider matrix effects and
                other evidence.</p>
        </aside>
    </main>
    <div class="actionbar"><button class="btn primary" id="showResults">Show Results</button><button
            class="btn secondary" id="clear">Clear values</button></div>
    <script>
        const groups = [
            { key: 'priority', title: 'USEPA 16 – Parent PAHs', items: [['NAP', 'Naphthalene'], ['ACY', 'Acenaphthylene'], ['ACE', 'Acenaphthene'], ['FLU', 'Fluorene'], ['PHE', 'Phenanthrene'], ['ANT', 'Anthracene'], ['FLT', 'Fluoranthene'], ['PYR', 'Pyrene'], ['BaA', 'Benzo[a]anthracene'], ['CHR', 'Chrysene'], ['BbF', 'Benzo[b]fluoranthene'], ['BkF', 'Benzo[k]fluoranthene'], ['BaP', 'Benzo[a]pyrene'], ['IPY', 'Indeno[1,2,3-cd]pyrene'], ['DahA', 'Dibenzo[a,h]anthracene'], ['BPE', 'Benzo[g,h,i]perylene']] },
            { key: 'additional', title: 'Additional Parent PAHs', items: [['BeP', 'Benzo(e)pyrene'], ['COR', 'Coronene']] },
            { key: 'alkylated', title: 'Alkylated PAHs', items: [['RET', 'Retene'], ['MPHE', 'Methylphenanthrenes'], ['1-MPHE', '1-Methylphenanthrene'], ['2-MPHE', '2-Methylphenanthrene'], ['3-MPHE', '3-Methylphenanthrene'], ['9-MPHE', '9-Methylphenanthrene'], ['C2-PHE', 'Dimethylphenanthrene homologues (C2-alkyl phenanthrenes)'], ['C3-PHE', 'Trimethylphenanthrene homologues (C3-alkyl phenanthrenes)']] },
            { key: 'sulphur', title: 'Sulphur Containing PAHs', items: [['DBT', 'Dibenzothiophene'], ['C2-DBT', 'Dimethyldibenzothiophene homologues'], ['C3-DBT', 'Trimethyldibenzothiophene homologues']] },
            { key: 'homologues', title: 'Parent and Alkylated Homologues', items: [['NAP-series', 'Naphthalene Series', 2], ['PHE-series', 'Phenanthrene Series', 3], ['DBT-series', 'Dibenzothiophene Series', 3], ['FLT-series', 'Fluoranthene Series', 4], ['PYR-series', 'Pyrene Series', 4]] },
            { key: 'other', title: 'Other PAH Groups', items: [['NAPs', 'Naphthalene series'], ['PHEs', 'Phenanthrene Series'], ['DBTs', 'Dibenzothiophene Series'], ['FLTs', 'Fluoranthene series'], ['PYRs', 'Pyrene Series']] }
        ];
        const compounds = groups.flatMap(group => group.items);
        const pahCodes = compounds.map(([code]) => code).filter(code => !code.includes('DBT') && !code.endsWith('-series') && !['NAPs','PHEs','FLTs','PYRs'].includes(code));
        const groupHost = document.getElementById('groups'); const touched = new Set();
        function buildInputs() {
            let rowNumber = 0;
            groups.forEach(group => {
                const section = document.createElement('section'); section.className = 'group'; section.dataset.group = group.key;
                const title = document.createElement('h3'); title.textContent = group.title; section.append(title);
                const wrap = document.createElement('div'); wrap.className = 'table-wrap';
                const table = document.createElement('table'); table.className = 'data-table';
                const firstColumn = group.key === 'homologues' ? 'Rings' : 'No.';
                table.innerHTML = `<thead><tr><th>${firstColumn}</th><th>PAH Name</th><th>Short form</th><th>Concentration</th></tr></thead>`;
                const body = document.createElement('tbody');
                group.items.forEach(([code, name, rings], itemIndex) => {
                    const tr = document.createElement('tr'); tr.dataset.code = code; tr.dataset.search = `${name} ${code}`.toLowerCase();
                    const baseNumber = { priority: 1, additional: 17, alkylated: 19, sulphur: 27, other: 30 }; const firstCell = group.key === 'homologues' ? rings : baseNumber[group.key] + itemIndex;
                    tr.innerHTML = `<td>${firstCell}</td><td class="compound-name">${name}</td><td class="short">${code}</td><td><input class="concentration" type="number" min="0" step="any" inputmode="decimal" placeholder="Enter value" aria-label="${name} concentration"></td>`;
                    tr.querySelector('input').addEventListener('input', () => { touched.add(code); refreshDerived() }); body.append(tr);
                });
                table.append(body); wrap.append(table); section.append(wrap); groupHost.append(section);
            });
        }
        buildInputs();        const derivedTotals = [
        ];
        function refreshDerived() {
            const values = {};
            for (const [code] of compounds) { const row = [...document.querySelectorAll('.data-table tr')].find(item => item.dataset.code === code); values[code] = Number(row?.querySelector('input')?.value || 0) }
            derivedTotals.forEach(item => { const output = document.getElementById(`derived-${item.code}`); if (!output) return; const complete = item.codes.every(code => touched.has(code)); output.textContent = complete ? format(sum(values,item.codes)) : 'Enter all required PAH values' });
        }
        function buildDerivedRows() {
            const body = document.querySelector('.group[data-group="other"] tbody');
            derivedTotals.forEach(item => { const row = document.createElement('tr'); row.dataset.search = `${item.name} ${item.code}`.toLowerCase(); row.innerHTML = `<td>${item.number}</td><td class="compound-name">${item.name}</td><td class="short">${item.code}</td><td><span class="derived-value" id="derived-${item.code}">Enter all required PAH values</span></td>`; body.append(row) });
        }
        buildDerivedRows();
        function collect() { const values = {}; for (const [code] of compounds) { const input = [...document.querySelectorAll('.data-table tr')].find(row => row.dataset.code === code)?.querySelector('input'); values[code] = Number(input?.value || 0); if (!Number.isFinite(values[code]) || values[code] < 0) return { values, issue: `Enter a valid non-negative concentration for ${code}.` } } return { values, issue: '' } }
        function refreshFilters() { const filter = document.querySelector('.filters button.active')?.dataset.filter || 'all', query = document.getElementById('search').value.trim().toLowerCase(); document.querySelectorAll('.group').forEach(section => { const categoryVisible = filter === 'all' || section.dataset.group === filter; let any = false; section.querySelectorAll('tbody tr').forEach(row => { const match = categoryVisible && row.dataset.search.includes(query); row.hidden = !match; if (match) any = true }); section.hidden = !any }) }
        document.querySelectorAll('.filters button').forEach(button => button.addEventListener('click', () => { document.querySelector('.filters button.active').classList.remove('active'); button.classList.add('active'); refreshFilters() })); document.getElementById('search').addEventListener('input', refreshFilters); const ratios = [
            { name: 'Anthracene isomer ratio', formula: 'ANT / (ANT + PHE)', calc: v => quot(v.ANT, v.ANT + v.PHE), interpret: x => x < .10 ? 'Petrogenic (< 0.10)' : x > .10 ? 'Pyrogenic (> 0.10)' : 'At threshold (0.10)' },
            { name: 'Fluoranthene isomer ratio', formula: 'FLT / (FLT + PYR)', calc: v => quot(v.FLT, v.FLT + v.PYR), interpret: x => x < .40 ? 'Petrogenic (< 0.40)' : x <= .50 ? 'Liquid fossil fuel combustion (0.40–0.50)' : 'Grass, wood, or coal combustion (> 0.50)' },
            { name: 'Benzo[a]anthracene ratio', formula: 'BaA / (BaA + CHR)', calc: v => quot(v.BaA, v.BaA + v.CHR), interpret: x => x < .20 ? 'Petrogenic (< 0.20)' : x <= .35 ? 'Mixed petrogenic and combustion sources (0.20–0.35)' : 'Pyrogenic, high-temperature combustion (> 0.35)' },
            { name: 'Indeno[1,2,3-cd]pyrene ratio', formula: 'IPY / (IPY + BPE)', calc: v => quot(v.IPY, v.IPY + v.BPE), interpret: x => x < .20 ? 'Petrogenic (< 0.20)' : x <= .50 ? 'Liquid fossil fuel combustion / vehicular emissions (0.20–0.50)' : 'Grass, wood, or coal combustion (> 0.50)' },
            { name: 'Benzofluoranthene ratio', formula: 'BbF / BkF', calc: v => quot(v.BbF, v.BkF), interpret: x => { const a = []; if (x >= 1.1 && x <= 1.5) a.push('Motor vehicle exhaust marker (1.1–1.5)'); if (x >= 2.5 && x <= 2.9) a.push('Aluminum smelter marker (2.5–2.9)'); if (x > .5) a.push('Above 0.50; diesel marker noted as matrix-dependent'); return a.length ? a.join('; ') : 'No listed marker range matched' } },
            { name: 'Phenanthrene / anthracene', formula: 'PHE / ANT', calc: v => quot(v.PHE, v.ANT), interpret: x => x > 15 ? 'Petrogenic dominance (> 15)' : x > 10 ? 'Petrogenic indication (> 10; stronger criterion > 15)' : 'Pyrogenic dominance (< 10)' },
            { name: 'Fluoranthene / pyrene', formula: 'FLT / PYR', calc: v => quot(v.FLT, v.PYR), interpret: x => x < 1 ? 'Petrogenic origin (< 1.0)' : x > 1 ? 'Pyrogenic origin (> 1.0)' : 'At threshold (1.0)' },
            { name: 'Chrysene / benzo[a]anthracene', formula: 'CHR / BaA', calc: v => quot(v.CHR, v.BaA), interpret: x => x > 1 ? 'Petrogenic origin (> 1.0)' : x < 1 ? 'Pyrogenic origin (< 1.0)' : 'At threshold (1.0)' },
            { name: 'Traffic emission ratio', formula: 'BaP / BPE', calc: v => quot(v.BaP, v.BPE), interpret: x => x < .60 ? 'Non-traffic / stationary, industrial, or coal emissions (< 0.60)' : x > .60 ? 'Traffic / motor vehicle emissions (> 0.60)' : 'At threshold (0.60)' },
            { name: 'Diesel vs. gasoline ratio', formula: 'PYR / BaP', calc: v => quot(v.PYR, v.BaP), interpret: x => x < 1 ? 'Gasoline exhaust indication (< 1.0)' : near(x, 10, .5) ? 'Near the approximate diesel exhaust marker (~10)' : 'No listed threshold matched' },
            { name: 'BPE / BaP exhaust ratio', formula: 'BPE / BaP', calc: v => quot(v.BPE, v.BaP), interpret: x => x >= 1.2 && x <= 2.2 ? 'Diesel exhaust marker (1.2–2.2)' : x >= 2.5 && x <= 3.3 ? 'Gasoline exhaust marker (2.5–3.3)' : 'No listed marker range matched' },
            { name: 'Coronene traffic marker', formula: 'COR / BPE', calc: v => quot(v.COR, v.BPE), interpret: x => x > .4 ? `Elevated (> 0.4; gasoline vehicle marker; supplied range extends to ~1.0)` : 'Low; diesel or stationary combustion indication' },
            { name: 'Coniferous biomass marker', formula: 'RET / (RET + CHR)', calc: v => quot(v.RET, v.RET + v.CHR), interpret: x => x > .5 ? 'Coniferous / softwood combustion marker (> 0.50)' : 'Low retene; fossil fuel combustion indication' },
            { name: 'Photochemical aging ratio', formula: 'BeP / (BeP + BaP)', calc: v => quot(v.BeP, v.BeP + v.BaP), interpret: x => near(x, .5, .02) ? 'Near 0.50; fresh combustion indication' : x > .5 ? 'Aged / photodegraded aerosol indication (> 0.50)' : 'Below 0.50; not indicative of aging by supplied threshold' },
            { name: 'Ring-number ratio', formula: 'LMW / HMW', calc: v => quot(sum(v, ['NAP', 'ACY', 'ACE', 'FLU', 'PHE', 'ANT']), sum(v, ['FLT', 'PYR', 'BaA', 'CHR', 'BbF', 'BkF', 'BaP', 'IPY', 'DahA', 'BPE'])), interpret: x => x > 1 ? 'Petrogenic dominance (> 1.0)' : x < 1 ? 'Pyrogenic dominance (< 1.0)' : 'At threshold (1.0)' },
            { name: 'Combustion PAH fraction', formula: 'ΣCOMB / ΣPAHs', calc: v => { const comb = ['FLT', 'PYR', 'BaA', 'CHR', 'BbF', 'BkF', 'BaP', 'IPY', 'DahA']; return quot(sum(v, comb), sum(v, pahCodes)) }, interpret: x => x < .30 ? 'Petrogenic (< 0.30)' : x <= .70 ? 'Mixed sources (0.30–0.70)' : 'High-temperature combustion (> 0.70)' }
        ];
        const required = { 0: ['ANT', 'PHE'], 1: ['FLT', 'PYR'], 2: ['BaA', 'CHR'], 3: ['IPY', 'BPE'], 4: ['BbF', 'BkF'], 5: ['PHE', 'ANT'], 6: ['FLT', 'PYR'], 7: ['CHR', 'BaA'], 8: ['BaP', 'BPE'], 9: ['PYR', 'BaP'], 10: ['BPE', 'BaP'], 11: ['COR', 'BPE'], 12: ['RET', 'CHR'], 13: ['BeP', 'BaP'], 14: ['NAP', 'ACY', 'ACE', 'FLU', 'PHE', 'ANT', 'FLT', 'PYR', 'BaA', 'CHR', 'BbF', 'BkF', 'BaP', 'IPY', 'DahA', 'BPE'], 15: pahCodes }; const thresholdGuides = [
            '&lt; 0.10: Petrogenic (unburned petroleum / fossil fuels)<br>&gt; 0.10: Pyrogenic (combustion processes)',
            '&lt; 0.40: Petrogenic (unburned petroleum)<br>0.40–0.50: Liquid fossil fuel combustion (vehicle exhaust, crude oil)<br>&gt; 0.50: Grass, wood, or coal combustion',
            '&lt; 0.20: Petrogenic<br>0.20–0.35: Mixed petrogenic and combustion sources<br>&gt; 0.35: Pyrogenic (high-temperature combustion)',
            '&lt; 0.20: Petrogenic<br>0.20–0.50: Liquid fossil fuel combustion (vehicular emissions)<br>&gt; 0.50: Grass, wood, or coal combustion',
            '1.1–1.5: Motor vehicle exhaust<br>2.5–2.9: Aluminum smelter emissions<br>&gt; 0.50: Diesel emissions marker (matrix-dependent)',
            '&gt; 10 (or &gt; 15): Petrogenic dominance<br>&lt; 10: Pyrogenic dominance',
            '&lt; 1.0: Petrogenic origin<br>&gt; 1.0: Pyrogenic origin',
            '&gt; 1.0: Petrogenic origin<br>&lt; 1.0: Pyrogenic origin',
            '&lt; 0.60: Non-traffic (stationary / industrial / coal)<br>&gt; 0.60: Traffic / motor vehicle emissions',
            '~ 10: Diesel engine exhaust<br>&lt; 1.0: Gasoline engine exhaust',
            '1.2–2.2: Diesel exhaust<br>2.5–3.3: Gasoline exhaust',
            'Elevated (&gt; 0.4–1.0): Gasoline vehicle exhaust<br>Low: Diesel or stationary combustion',
            '&gt; 0.50 (or elevated): Coniferous / softwood combustion<br>Low / ~ 0: Fossil fuel combustion',
            '≈ 0.50: Fresh combustion emissions<br>&gt; 0.50: Aged / photodegraded aerosols (BaP degrades faster in UV)',
            '&gt; 1.0: Petrogenic dominance (2–3 ring PAHs)<br>&lt; 1.0: Pyrogenic dominance (4–6 ring PAHs)',
            '&lt; 0.30: Petrogenic<br>0.30–0.70: Mixed sources<br>&gt; 0.70: High-temperature combustion (COMB = 9 non-alkylated 4–6 ring PAHs)'
        ];
        function quot(a, b) { return b === 0 ? null : a / b }
        function sum(v, keys) { return keys.reduce((total, key) => total + (v[key] ?? 0), 0) }
        function near(x, target, tolerance) { return Math.abs(x - target) <= tolerance } function format(x) { return Number(x.toPrecision(4)).toLocaleString(undefined, { maximumSignificantDigits: 4 }) }
        function calculate() { const { values, issue } = collect(); document.getElementById('error').textContent = issue; if (issue) return; if (touched.size < 2) { document.getElementById('error').textContent = 'Enter at least two compound values before calculating.'; return } const cards = document.getElementById('results'); cards.innerHTML = ''; let calculated = 0; ratios.forEach((ratio, index) => { if (!required[index].every(code => touched.has(code))) return; const value = ratio.calc(values); if (value === null || !Number.isFinite(value)) return; calculated++; const card = document.createElement('article'); card.className = 'result-card'; card.innerHTML = `<div class="result-top"><div><strong>${ratio.name}</strong><div class="ratio">${ratio.formula}</div></div><div class="value">${format(value)}</div></div><div class="interp">${ratio.interpret(value)}</div><div class="threshold-guide"><strong>Threshold guide</strong><br>${thresholdGuides[index]}</div>`; cards.append(card) }); document.getElementById('resultStatus').textContent = `${calculated} ratio${calculated === 1 ? '' : 's'} calculated · ${touched.size} measured values`; document.getElementById('measured').innerHTML = [...touched].map(code => { const info = compounds.find(item => item[0] === code); const row = [...document.querySelectorAll('.data-table tr')].find(item => item.dataset.code === code); return `<span>${info[1]} (${code}): ${format(Number(row.querySelector('input').value || 0))} ${document.getElementById('unit').value}</span>` }).join(''); if (!calculated) cards.innerHTML = '<div class="empty">No listed ratio can be calculated from these values. Check that the compounds used in a ratio have non-zero denominators.</div>' }
        document.getElementById('showResults').onclick = calculate; document.getElementById('clear').onclick = () => { document.querySelectorAll('.concentration').forEach(input => input.value = ''); touched.clear(); document.getElementById('measured').innerHTML = ''; document.getElementById('results').innerHTML = '<div class="empty">Your calculated ratios and source interpretations will appear here.</div>'; document.getElementById('resultStatus').textContent = 'Enter values, then select Show Results'; document.getElementById('error').textContent = '' };</script>
</body>

</html>












"""


def scope_css(css: str) -> str:
    """Keep the original dashboard styles inside its own app container."""
    output: list[str] = []
    position = 0
    while position < len(css):
        opening = css.find("{", position)
        if opening < 0:
            output.append(css[position:])
            break

        selector_text = css[position:opening].strip()
        depth = 1
        closing = opening + 1
        while closing < len(css) and depth:
            if css[closing] == "{":
                depth += 1
            elif css[closing] == "}":
                depth -= 1
            closing += 1
        if depth:
            output.append(css[position:])
            break

        rules = css[opening + 1:closing - 1]
        if selector_text.startswith(("@media", "@supports", "@container")):
            rules = scope_css(rules)
        elif not selector_text.startswith("@"):
            selectors = []
            for selector in selector_text.split(","):
                selector = selector.strip()
                if selector in (":root", "html", "body"):
                    selectors.append("#pymdr-root")
                elif selector.startswith("body "):
                    selectors.append("#pymdr-root " + selector[5:])
                elif selector == "*":
                    selectors.append("#pymdr-root, #pymdr-root *")
                else:
                    selectors.append("#pymdr-root " + selector)
            selector_text = ", ".join(selectors)

        output.append(f"{selector_text} {{{rules}}}")
        position = closing
    return "".join(output)


style_match = re.search(r"<style[^>]*>(.*?)</style>", SOURCE_HTML, re.I | re.S)
body_match = re.search(r"<body[^>]*>(.*?)</body>", SOURCE_HTML, re.I | re.S)
if not style_match or not body_match:
    st.error("The original MDR dashboard markup could not be loaded.")
    st.stop()

page_content = (
    '<div id="pymdr-root">'
    + body_match.group(1)
    + "</div>"
    + "<style>"
    + scope_css(style_match.group(1))
    + "</style>"
)
st.html(page_content, unsafe_allow_javascript=True)
