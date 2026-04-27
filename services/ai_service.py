# from groq import Groq
# from config import GROQ_API_KEY

# client = Groq(api_key=GROQ_API_KEY)

# def _try_float(val):
#     try: return float(val)
#     except: return None

# def generate_ai_analysis(data, user_query=None, sql=None):
#     if not data:
#         return {
#             "benefits":      ["No data found.", "Query returned empty result."],
#             "disadvantages": ["Empty result set.", "Nothing to analyze."],
#             "suggestions":   ["Check your query.", "Check database content."],
#         }

#     keys      = list(data[0].keys())
#     stats_txt = ""
#     for k in keys:
#         vals = [float(r[k]) for r in data if _try_float(r[k]) is not None]
#         if vals:
#             stats_txt += f"\n  {k}: min={min(vals):,.0f} max={max(vals):,.0f} avg={sum(vals)/len(vals):,.1f} total={sum(vals):,.0f}"

#     rows_txt = "\n".join(str({k: r[k] for k in keys}) for r in data[:20])

#     prompt = f"""You are a data analyst. Analyze this query result data only.
# Rows: {len(data)} | Columns: {', '.join(keys)}
# Stats:{stats_txt or ' none'}
# Data:\n{rows_txt}

# === YOUR TASK ===
# Analyze the DATA VALUES above. Do NOT comment on the SQL query or how data was fetched.
# Focus on:
# - What patterns, trends, or standout values do you see in this data? What would be most valuable to visualize in charts?
# - What are the strengths or notable positives in this dataset that should be highlighted in visualizations?
# - What gaps, anomalies, or weaknesses exist in the data that visualizations could reveal?
# - What actions or improvements could be made based on what this data shows?

# Additionally, provide specific visualization recommendations based on the data:
# - Which columns should be used for X-axis (categories/time)?
# - Which columns should be used for Y-axis (numerical values)?
# - What chart types would best represent this data (bar, line, pie, scatter, etc.)?
# - What key insights should the visualizations emphasize?

# Respond in EXACTLY this format (no extra text, no markdown):

# BENEFITS:
# - [What is good/strong/notable in this data - e.g. high values, clear leaders, positive trends]
# - [Another positive insight from the data]
# - [Another positive insight from the data]

# DISADVANTAGES:
# - [What is weak/missing/concerning in this data - e.g. low values, gaps, outliers]
# - [Another limitation or problem visible in the data]
# - [Another limitation or problem visible in the data]

# SUGGESTIONS:
# - [What should be done based on what this data shows - actionable recommendation]
# - [Another actionable suggestion based on the data]
# - [Another actionable suggestion based on the data]

# VISUALIZATION:
# - Best X-axis column: [column name]
# - Best Y-axis column: [column name]
# - Recommended chart types: [list 2-3 chart types]
# - Key insight to highlight: [what the visualization should show]
# """
#     try:
#         r = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[{"role": "user", "content": prompt}],
#             temperature=0.3
#         )
#         out = {"benefits": [], "disadvantages": [], "suggestions": [], "visualization": []}
#         sec = None
#         for line in r.choices[0].message.content.splitlines():
#             line = line.strip()
#             if   "BENEFITS:"      in line: sec = "benefits"
#             elif "DISADVANTAGES:" in line: sec = "disadvantages"
#             elif "SUGGESTIONS:"   in line: sec = "suggestions"
#             elif "VISUALIZATION:" in line: sec = "visualization"
#             elif line.startswith("- ") and sec:
#                 out[sec].append(line[2:])
#         # Ensure each section has at least 2 items
#         for k in out:
#             if len(out[k]) < 2:
#                 out[k].append("No additional insight available.")
#         return out
#     except Exception as e:
#         return {
#             "benefits":      ["Data retrieved successfully.", "Query executed without errors."],
#             "disadvantages": [str(e), "AI analysis could not be completed."],
#             "suggestions":   ["Review the data manually.", "Try a more specific query."],
#             "visualization": ["Use bar charts for comparison.", "Use line charts for trends over time."],
#         }



from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def _try_float(val):
    try: return float(val)
    except: return None

def generate_ai_analysis(data, user_query=None, sql=None):
    if not data:
        return {
            "benefits":      ["No data found.", "Query returned empty result."],
            "disadvantages": ["Empty result set.", "Nothing to analyze."],
            "suggestions":   ["Check your query.", "Check database content."],
            "visualization": [],
            "chart_config":  {"x_col": None, "y_col": None, "chart_types": ["bar"]},
        }

    keys         = list(data[0].keys())
    numeric_cols = [k for k in keys if any(_try_float(r.get(k)) is not None for r in data)]
    text_cols    = [k for k in keys if k not in numeric_cols]
    has_time_col = any(any(t in k.lower() for t in ["date","month","year","week","time","day"]) for k in keys)
    unique_first = len(set(str(r[keys[0]]) for r in data)) if keys else 0

    stats_txt = ""
    for k in numeric_cols:
        vals = [float(r[k]) for r in data if _try_float(r[k]) is not None]
        if vals:
            stats_txt += f"\n  {k}: min={min(vals):,.0f} max={max(vals):,.0f} avg={sum(vals)/len(vals):,.1f} total={sum(vals):,.0f}"

    rows_txt = "\n".join(str({k: r[k] for k in keys}) for r in data[:15])

    prompt = f"""You are a data visualization expert. Analyze this dataset and pick the BEST charts.

Dataset Info:
- Rows: {len(data)}
- All columns: {', '.join(keys)}
- Numeric columns: {', '.join(numeric_cols) or 'none'}
- Text/Category columns: {', '.join(text_cols) or 'none'}
- Has time/date column: {has_time_col}
- Unique values in first column: {unique_first}
- Stats:{stats_txt or ' none'}

Sample Data:
{rows_txt}

=== CHART SELECTION RULES (follow strictly) ===
- BAR chart: best for comparing categories (names, products, regions) with numeric values
- LINE chart: ONLY if there is a date/month/year/time column showing trend over time
- PIE chart: ONLY if 2-7 categories showing parts of a whole (share/distribution)
- SCATTER: ONLY if 2+ numeric columns to show correlation
- HISTOGRAM: ONLY if analyzing frequency distribution of one numeric column
- Choose MAX 2 chart types. Pick only what truly fits the data.

=== YOUR TASK ===
Analyze the data. Pick best 1-2 charts. Choose best columns.

Respond in EXACTLY this format (no extra text, no markdown):

BENEFITS:
- [positive insight from data]
- [another positive insight]
- [another positive insight]

DISADVANTAGES:
- [weakness or concern in data]
- [another limitation]
- [another limitation]

SUGGESTIONS:
- [actionable recommendation]
- [another suggestion]
- [another suggestion]

VISUALIZATION:
- X_COL: [exact column name for x-axis/categories]
- Y_COL: [exact column name for y-axis/values, must be numeric]
- CHARTS: [comma-separated, e.g: bar or bar,line or pie or bar,scatter]
- INSIGHT: [one line what the chart will show]
"""

    try:
        r = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        out = {"benefits": [], "disadvantages": [], "suggestions": [], "visualization": [], "chart_config": {}}
        sec = None
        chart_config = {"x_col": None, "y_col": None, "chart_types": []}

        # Case-insensitive key lookup helper
        keys_lower = {k.lower(): k for k in keys}

        def match_col(val):
            """Match AI-returned column name to actual column (case-insensitive, fuzzy)"""
            val = val.strip().strip(",.\"' ")
            if val in keys:
                return val
            if val.lower() in keys_lower:
                return keys_lower[val.lower()]
            # partial match
            for k in keys:
                if val.lower() in k.lower() or k.lower() in val.lower():
                    return k
            return None

        for line in r.choices[0].message.content.splitlines():
            line = line.strip()
            if   "BENEFITS:"      in line: sec = "benefits"
            elif "DISADVANTAGES:" in line: sec = "disadvantages"
            elif "SUGGESTIONS:"   in line: sec = "suggestions"
            elif "VISUALIZATION:" in line: sec = "visualization"
            elif line.startswith("- ") and sec:
                content = line[2:].strip()
                if sec == "visualization":
                    out["visualization"].append(content)
                    upper = content.upper()
                    if upper.startswith("X_COL:"):
                        val = content.split(":", 1)[-1].strip()
                        matched = match_col(val)
                        if matched:
                            chart_config["x_col"] = matched
                    elif upper.startswith("Y_COL:"):
                        val = content.split(":", 1)[-1].strip()
                        matched = match_col(val)
                        if matched and any(_try_float(row.get(matched)) is not None for row in data):
                            chart_config["y_col"] = matched
                    elif upper.startswith("CHARTS:"):
                        raw = content.split(":", 1)[-1].lower()
                        for ct in ["bar", "line", "pie", "scatter", "histogram"]:
                            if ct in raw:
                                chart_config["chart_types"].append(ct)
                    elif upper.startswith("INSIGHT:"):
                        chart_config["insight"] = content.split(":", 1)[-1].strip()
                else:
                    out[sec].append(content)

        # Fallback defaults
        if not chart_config["x_col"]:
            chart_config["x_col"] = text_cols[0] if text_cols else keys[0]
        if not chart_config["y_col"]:
            chart_config["y_col"] = numeric_cols[0] if numeric_cols else None
        if not chart_config["chart_types"]:
            chart_config["chart_types"] = ["bar"]

        out["chart_config"] = chart_config

        for k in ["benefits", "disadvantages", "suggestions"]:
            if len(out[k]) < 2:
                out[k].append("No additional insight available.")

        return out

    except Exception as e:
        return {
            "benefits":      ["Data retrieved successfully.", "Query executed without errors."],
            "disadvantages": [str(e), "AI analysis could not be completed."],
            "suggestions":   ["Review the data manually.", "Try a more specific query."],
            "visualization": [],
            "chart_config":  {"x_col": None, "y_col": None, "chart_types": ["bar"]},
        }