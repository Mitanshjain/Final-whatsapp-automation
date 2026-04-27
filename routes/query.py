import os
from flask import Blueprint, render_template, request, session, redirect, url_for, send_file
from services.sql_service import generate_sql, get_db
from services.ai_service import generate_ai_analysis
from services.pdf_service import generate_pdf

query_bp = Blueprint('query_bp', __name__)

@query_bp.route('/query', methods=['GET', 'POST'])
def query_page():
    if 'user' not in session:
        return redirect(url_for('home'))

    result = sql = None
    if request.method == 'POST':
        user_query = request.form.get('query')
        try:
            sql = generate_sql(user_query)
            if not sql.lower().startswith("select"):
                return render_template('query.html', result="Only SELECT allowed", sql=None)

            db = get_db()
            cursor = db.cursor(dictionary=True)
            cursor.execute(sql)
            result = cursor.fetchall()
            cursor.close(); db.close()

            analysis = generate_ai_analysis(result, user_query, sql)
            pdf_path = os.path.join(os.getcwd(), "static", "output.pdf")
            generate_pdf(result, pdf_path, user_query, sql, analysis)
            session['pdf_path'] = pdf_path

        except Exception as e:
            result = f"Error: {str(e)}"

    return render_template('query.html', result=result, sql=sql)

@query_bp.route('/download_pdf')
def download_pdf():
    pdf_path = session.get('pdf_path')
    if pdf_path and os.path.exists(pdf_path):
        return send_file(pdf_path, as_attachment=True)
    return "No PDF available"