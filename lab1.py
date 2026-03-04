from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def build_lab_pdf(output_file: str = "labo1_design_patterns.pdf") -> Path:
	output_path = Path(__file__).with_name(output_file)

	doc = SimpleDocTemplate(str(output_path), pagesize=A4)
	styles = getSampleStyleSheet()

	title = Paragraph("Labo 1 — Identifier les Design Patterns", styles["Title"])
	subtitle = Paragraph(
		"But : reconnaître et classifier les patterns dans des cas réels.",
		styles["Normal"],
	)

	table_data = [
		["Use Case", "Pattern", "Justification"],
		["Chatbot FAQ", "Réflexe", "Réponse directe à une question fréquente sans mémoire longue."],
		["Assistant personnel", "Mémoire", "Stocke le contexte utilisateur pour personnaliser les réponses."],
		["Chat PDF", "RAG", "Récupère des passages du document puis génère une réponse fondée sur ces sources."],
		["Équipe collaborative", "Multi-Agent", "Plusieurs agents spécialisés coopèrent pour résoudre une tâche complexe."],
	]

	table = Table(table_data, colWidths=[130, 120, 260])
	table.setStyle(
		TableStyle(
			[
				("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
				("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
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

	justifications = [
		"Réflexe : la réponse est immédiate, basée sur un mapping question-réponse prédéfini.",
		"Mémoire : le système conserve l'historique ou les préférences pour adapter les interactions futures.",
		"RAG : l'agent combine recherche d'information (retrieval) et génération de texte (generation).",
		"Multi-Agent : des agents distincts partagent le travail selon leurs rôles pour améliorer la qualité globale.",
	]

	elements = [title, Spacer(1, 8), subtitle, Spacer(1, 16), table, Spacer(1, 16)]
	elements.append(Paragraph("Justification courte (1 phrase / pattern)", styles["Heading3"]))

	for item in justifications:
		elements.append(Paragraph(f"• {item}", styles["Normal"]))
		elements.append(Spacer(1, 6))

	doc.build(elements)
	return output_path


if __name__ == "__main__":
	generated_file = build_lab_pdf()
	print(f"PDF généré : {generated_file}")
