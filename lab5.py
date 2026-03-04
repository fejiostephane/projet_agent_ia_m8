from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def build_lab5_pdf(output_file: str = "labo5_vision_futuriste_2026_2027.pdf") -> Path:
	output_path = Path(__file__).with_name(output_file)
	doc = SimpleDocTemplate(str(output_path), pagesize=A4)
	styles = getSampleStyleSheet()

	title = Paragraph("Labo 5 — Étude prospective (2026-2027)", styles["Title"])
	subtitle = Paragraph(
		"Vision : Agent autonome de confiance pour la décision stratégique durable.",
		styles["Normal"],
	)

	vision_block = Paragraph(
		"<b>1) Vision futuriste</b><br/>"
		"En 2026-2027, l'agent du futur agit comme un co-pilote cognitif : il anticipe, "
		"explique ses choix et adapte ses plans selon les contraintes business, réglementaires "
		"et environnementales en temps réel.",
		styles["BodyText"],
	)

	architecture_block = Paragraph(
		"<b>2) Architecture proposée</b><br/>"
		"• Couche perception : ingestion multi-sources (documents, API, signaux terrain).<br/>"
		"• Couche cognition : RAG + mémoire longue + planification hiérarchique.<br/>"
		"• Couche exécution : agents spécialisés (Research, Risk, Writer, Compliance).<br/>"
		"• Couche contrôle : moteur de politiques, logs de décisions, validation humaine.",
		styles["BodyText"],
	)

	frameworks_block = Paragraph(
		"<b>3) Frameworks combinés</b><br/>"
		"• LlamaIndex : base de connaissance et retrieval contextualisé (RAG).<br/>"
		"• LangGraph : graphe d'états explicite pour l'orchestration fiable.<br/>"
		"• CrewAI : coordination d'agents par rôles et responsabilités.<br/>"
		"• Semantic Kernel : planification dynamique et chaînage de compétences/outils.",
		styles["BodyText"],
	)

	governance_block = Paragraph(
		"<b>4) Mécanismes de gouvernance</b><br/>"
		"• Policy-as-code : règles de conformité exécutables avant toute action critique.<br/>"
		"• Human-in-the-loop : approbation obligatoire pour décisions à fort impact.<br/>"
		"• Traçabilité totale : journal des sources, versions de prompts et état du graphe.<br/>"
		"• Évaluation continue : KPI qualité, biais, coût, latence et robustesse.<br/>"
		"• Kill switch : arrêt sécurisé immédiat en cas de dérive comportementale.",
		styles["BodyText"],
	)

	conclusion = Paragraph(
		"<b>Conclusion :</b> la valeur en 2027 ne viendra pas d'un LLM isolé, "
		"mais d'une architecture hybride gouvernée, explicable et auditée de bout en bout.",
		styles["Italic"],
	)

	elements = [
		title,
		Spacer(1, 10),
		subtitle,
		Spacer(1, 14),
		vision_block,
		Spacer(1, 10),
		architecture_block,
		Spacer(1, 10),
		frameworks_block,
		Spacer(1, 10),
		governance_block,
		Spacer(1, 12),
		conclusion,
	]

	doc.build(elements)
	return output_path


if __name__ == "__main__":
	generated_file = build_lab5_pdf()
	print(f"PDF généré : {generated_file}")
