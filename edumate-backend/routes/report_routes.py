from flask import Blueprint, send_file, request, current_app
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from bson import ObjectId
import os

report_bp = Blueprint("report", __name__)

@report_bp.route("/generate-report", methods=["GET"])
def generate_report():
    try:
        student_id = request.args.get("student_id")

        if not student_id:
            return {"error": "student_id required"}, 400

        mongo = current_app.mongo

        # ✅ Get latest stress record
        stress_data = mongo.db.stressRecord.find_one(
            {"student_id": ObjectId(student_id)},
            sort=[("timestamp", -1)]
        )

        # ✅ File path
        file_path = os.path.join(os.getcwd(), "report.pdf")

        doc = SimpleDocTemplate(file_path)
        styles = getSampleStyleSheet()

        content = []

        # Title
        content.append(Paragraph("Student Analysis Report", styles["Title"]))
        content.append(Spacer(1, 20))

        # --------------------
        # Performance Section
        # --------------------
        content.append(Paragraph("Performance Analysis", styles["Heading2"]))
        content.append(Paragraph("Performance data not integrated yet.", styles["BodyText"]))
        content.append(Spacer(1, 15))

        # --------------------
        # Stress Section (REAL)
        # --------------------
        content.append(Paragraph("Stress Analysis", styles["Heading2"]))

        if stress_data:
            content.append(
                Paragraph(f"Stress Level: {stress_data['stress_level']}", styles["BodyText"])
            )
            content.append(Spacer(1, 10))
            content.append(
                Paragraph(stress_data["analysis"], styles["BodyText"])
            )
        else:
            content.append(
                Paragraph("No stress data available.", styles["BodyText"])
            )

        doc.build(content)

        return send_file(file_path, as_attachment=True)

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": str(e)}, 500