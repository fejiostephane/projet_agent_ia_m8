from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def build_lab2_pdf(output_file: str = "labo2_patterns_frameworks.pdf") -> Path:
	output_path = Path(__file__).with_name(output_file)

	doc = SimpleDocTemplate(str(output_path), pagesize=A4)
	styles = getSampleStyleSheet()

	title = Paragraph("Labo 2 — Associer Patterns et Frameworks", styles["Title"])
	objective = Paragraph(
		"But : choisir le framework le plus adapté à chaque pattern.",
		styles["Normal"],
	)

	table_data = [
		["Pattern", "Framework idéal", "Pourquoi"],
		["RAG", "LlamaIndex", "Indexation documentaire et retrieval optimisé sur corpus."],
		["Planner", "Semantic Kernel", "Planification dynamique par étapes avec orchestration de fonctions."],
		["Multi-Agent", "CrewAI", "Coordination d'équipe d'agents avec rôles et collaboration structurée."],
	]

	table = Table(table_data, colWidths=[110, 140, 260])
	table.setStyle(
		TableStyle(
			[
				("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
				("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
				("GRID", (0, 0), (-1, -1), 0.8, colors.black),
				("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
				("ALIGN", (0, 0), (-1, 0), "CENTER"),
				("LEFTPADDING", (0, 0), (-1, -1), 8),
				("RIGHTPADDING", (0, 0), (-1, -1), 8),
				("TOPPADDING", (0, 0), (-1, -1), 6),
				("BOTTOMPADDING", (0, 0), (-1, -1), 6),
			]
		)
	)

	hybrid_title = Paragraph("Combinaison hybride originale", styles["Heading3"])
	hybrid_name = Paragraph(
		"LlamaIndex + Semantic Kernel + CrewAI",
		styles["Heading4"],
	)
	hybrid_explanation = Paragraph(
		"Cette combinaison utilise LlamaIndex pour rechercher des preuves dans les documents (RAG), "
		"Semantic Kernel pour construire un plan d'action adaptatif, puis CrewAI pour répartir l'exécution "
		"entre plusieurs agents spécialisés (analyse, rédaction, vérification), ce qui améliore précision "
		"et robustesse sur des tâches complexes.",
		styles["Normal"],
	)

	elements = [
		title,
		Spacer(1, 8),
		objective,
		Spacer(1, 16),
		table,
		Spacer(1, 16),
		hybrid_title,
		Spacer(1, 6),
		hybrid_name,
		Spacer(1, 6),
		hybrid_explanation,
	]

	doc.build(elements)
	return output_path


if __name__ == "__main__":
	generated_file = build_lab2_pdf()
	print(f"PDF généré : {generated_file}")
