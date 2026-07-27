import os, io, json
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from fpdf import FPDF

from utils import clean_text, extract_text_from_pdf, redact_pii
from ranking_model import (get_semantic_score, analyze_skill_gap, 
                           get_semantic_score_simple, predict_company_tier,
                           analyze_behavioral_quality, check_integrity)
from role_data import JOB_ROLES
from company_data import COMPANY_VALUES

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Note: Keeping original PDF generator as provided 
def generate_detailed_pdf(candidate_name, role_matches, company_matches):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("helvetica", 'B', 20)
    pdf.cell(0, 15, "Candidate Assessment Report", ln=True, align='C')
    pdf.set_font("helvetica", '', 12)
    pdf.cell(0, 10, f"Candidate Name: {candidate_name}", ln=True, align='C')
    pdf.ln(5)

    pdf.set_font("helvetica", 'B', 14)
    pdf.cell(0, 10, "Cultural Compatibility Match", ln=True)
    for comp in company_matches:
        pdf.cell(0, 8, f"- {comp['company']}: {comp['fit_score']}% Match", ln=True)
    pdf.ln(5)

    for match in role_matches:
        pdf.set_fill_color(240, 240, 240)
        pdf.set_font("helvetica", 'B', 12)
        pdf.cell(0, 10, f" ROLE: {match['role']} ({match['score']}%)", 1, 1, 'L', True)
        pdf.set_font("helvetica", 'I', 10)
        pdf.cell(0, 7, f" Career Path: Recommended for {match.get('tier', 'General Tech')}", ln=True)
        pdf.multi_cell(0, 6, f"Status: {match['status']}. Gaps: {', '.join(match['gaps'])}")
        pdf.ln(5)
    return bytes(pdf.output(dest='S'))

@app.route("/", methods=["GET", "POST"])
def index():
    final_reports = []
    if request.method == "POST":
        files = request.files.getlist("resumes")
        for file in files:
            if not file.filename: continue
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(filepath)

            raw_text = extract_text_from_pdf(filepath)
            cleaned = clean_text(raw_text)

            # NEW: Advanced Screening Logic
            behavioral = analyze_behavioral_quality(raw_text)
            integrity = check_integrity(cleaned)
            safe_preview = redact_pii(raw_text[:500]) # For blind hiring display

            # Role & Tier Screening 
            role_matches = []
            for role_name in JOB_ROLES.keys():
                score = get_semantic_score(role_name, cleaned)
                # NOTE: thresholds recalibrated for TF-IDF's typical 0.0-0.4 range
                # (was 0.35/0.65, tuned for sentence-transformer embeddings which
                # scored higher). Treat these as a starting point — tune against
                # real resume samples once deployed.
                if score >= 0.15:
                    tier_pred = predict_company_tier(role_name, cleaned, score)
                    role_matches.append({
                        "role": role_name,
                        "score": round(float(score) * 100, 2),
                        "status": "Accepted" if score >= 0.30 else "Waitlist",
                        "tier": tier_pred,
                        "gaps": analyze_skill_gap(role_name, cleaned)
                    })
            
            # Company Matching 
            company_fits = []
            for company, info in COMPANY_VALUES.items():
                val_text = f"{info['description']} {' '.join(info['values'])}"
                fit_score = get_semantic_score_simple(val_text, cleaned)
                company_fits.append({"company": company, "fit_score": round(float(fit_score) * 100, 2)})

            role_matches.sort(key=lambda x: x["score"], reverse=True)
            company_fits.sort(key=lambda x: x["fit_score"], reverse=True)
            
            final_reports.append({
                "name": filename, 
                "matches": role_matches, 
                "company_matches": company_fits,
                "behavioral": behavioral,
                "integrity": integrity,
                "preview": safe_preview
            })
    return render_template("index.html", reports=final_reports)

@app.route("/download", methods=["POST"])
def download():
    # ... (Keep original download logic) 
    name = request.form.get("name", "Report")
    matches = json.loads(request.form.get("matches", "[]"))
    companies = json.loads(request.form.get("companies", "[]"))
    pdf_bytes = generate_detailed_pdf(name, matches, companies)
    buf = io.BytesIO(pdf_bytes)
    return send_file(buf, mimetype='application/pdf', as_attachment=True, download_name=f"{name}_Report.pdf")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)