import os
from pathlib import Path

from crewai import Agent, Crew, Process, Task

try:
	from llama_index.core import Document, Settings, VectorStoreIndex
	from llama_index.core.embeddings import MockEmbedding

	def build_rag_index(texts: list[str]):
		Settings.embed_model = MockEmbedding(embed_dim=384)
		documents = [Document(text=text) for text in texts]
		return VectorStoreIndex.from_documents(documents)

except ImportError:
	from llama_index import SimpleVectorIndex

	def build_rag_index(texts: list[str]):
		return SimpleVectorIndex.from_texts(texts)


def has_llm_credentials() -> bool:
	keys = [
		"OPENAI_API_KEY",
		"ANTHROPIC_API_KEY",
		"GROQ_API_KEY",
		"MISTRAL_API_KEY",
		"GEMINI_API_KEY",
		"AZURE_OPENAI_API_KEY",
	]
	return any(os.getenv(key) for key in keys)


def rag_query(index, question: str) -> str:
	retriever = index.as_retriever(similarity_top_k=2)
	nodes = retriever.retrieve(question)
	if not nodes:
		return "Aucun contexte pertinent trouvé."
	return "\n".join(node.text for node in nodes)


def run_crewai_pipeline(topic: str, rag_context: str) -> str:
	researcher = Agent(
		role="Researcher",
		goal="Rechercher infos via RAG",
		backstory="Tu identifies les points clés et les tendances à partir d'un contexte documentaire.",
		verbose=True,
		allow_delegation=False,
	)
	writer = Agent(
		role="Writer",
		goal="Synthétiser la réponse",
		backstory="Tu rédiges une synthèse claire, structurée et exploitable.",
		verbose=True,
		allow_delegation=False,
	)

	research_task = Task(
		description=(
			f"Sujet: {topic}\n"
			"Analyse le contexte RAG ci-dessous et extrais 5 insights actionnables.\n\n"
			f"Contexte RAG:\n{rag_context}"
		),
		expected_output="Une liste de 5 points clés argumentés.",
		agent=researcher,
	)

	writing_task = Task(
		description=(
			f"À partir des insights de recherche, rédige une synthèse finale sur: {topic}.\n"
			"Le résultat doit tenir en un court paragraphe + 3 puces de recommandations."
		),
		expected_output="Une synthèse finale en français avec recommandations.",
		agent=writer,
		context=[research_task],
	)

	crew = Crew(
		agents=[researcher, writer],
		tasks=[research_task, writing_task],
		process=Process.sequential,
		verbose=True,
	)

	result = crew.kickoff()
	return str(result)


def run_fallback_pipeline(topic: str, rag_context: str) -> str:
	researcher_notes = (
		f"[Researcher] Pour '{topic}', le contexte RAG met en avant: "
		"(1) agents plus autonomes, (2) personnalisation par mémoire, "
		"(3) fiabilité via RAG, (4) orchestration multi-agent, (5) coûts d'inférence à optimiser."
	)
	writer_summary = (
		"[Writer] Synthèse: en 2025, les systèmes IA performants combinent récupération documentaire, "
		"mémoire conversationnelle et coordination multi-agent pour améliorer précision et robustesse. "
		"Recommandations: prioriser la qualité des données, imposer une validation des sources, "
		"et instrumenter le suivi de performance."
	)
	return f"{researcher_notes}\n\nContexte utilisé:\n{rag_context}\n\n{writer_summary}"


def run_hybrid_agent(topic: str) -> str:
	corpus = [
		"En 2025, les assistants IA intègrent RAG pour citer des sources fiables et réduire les hallucinations.",
		"Les architectures multi-agent améliorent la spécialisation des rôles: recherche, synthèse, vérification.",
		"Les entreprises adoptent des workflows hybrides combinant mémoire, planification et récupération documentaire.",
	]

	index = build_rag_index(corpus)
	rag_context = rag_query(index, topic)

	if has_llm_credentials():
		return run_crewai_pipeline(topic, rag_context)
	return run_fallback_pipeline(topic, rag_context)


if __name__ == "__main__":
	selected_topic = "Analyse des tendances IA 2025"
	output = run_hybrid_agent(selected_topic)
	print("=== LABO 3 : AGENT HYBRIDE (RAG + MULTI-AGENT) ===")
	print(output)
	diagram_file = Path(__file__).with_name("lab3_orchestration.mmd")
	print(f"Schéma Mermaid: {diagram_file}")
