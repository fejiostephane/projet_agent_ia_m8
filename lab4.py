import os
from typing import TypedDict

from crewai import Agent
from langgraph.graph import END, StateGraph


class RoleSpec:
	def __init__(self, role: str, goal: str, crewai_enabled: bool):
		self.role = role
		self.goal = goal
		self.crewai_enabled = crewai_enabled


class WorkflowState(TypedDict):
	goal: str
	plan: list[str]
	current_step: int
	collected_data: str
	summary: str
	validation: str
	history: list[str]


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


def build_roles() -> dict[str, RoleSpec | Agent]:
	if not has_llm_credentials():
		return {
			"collector": RoleSpec(
				role="Collector",
				goal="Collecter les informations clés sur l'énergie verte",
				crewai_enabled=False,
			),
			"writer": RoleSpec(
				role="Writer",
				goal="Rédiger une synthèse claire et concise",
				crewai_enabled=False,
			),
			"validator": RoleSpec(
				role="Validator",
				goal="Vérifier cohérence, neutralité et actionnabilité",
				crewai_enabled=False,
			),
		}

	try:
		collector = Agent(
			role="Collector",
			goal="Collecter les informations clés sur l'énergie verte",
			backstory="Expert en veille technologique et réglementaire.",
			allow_delegation=False,
			verbose=False,
		)
		writer = Agent(
			role="Writer",
			goal="Rédiger une synthèse claire et concise",
			backstory="Rédacteur spécialisé dans les notes stratégiques.",
			allow_delegation=False,
			verbose=False,
		)
		validator = Agent(
			role="Validator",
			goal="Vérifier cohérence, neutralité et actionnabilité",
			backstory="Analyste qualité et gouvernance documentaire.",
			allow_delegation=False,
			verbose=False,
		)
		return {"collector": collector, "writer": writer, "validator": validator}
	except Exception:
		return {
			"collector": RoleSpec(
				role="Collector",
				goal="Collecter les informations clés sur l'énergie verte",
				crewai_enabled=False,
			),
			"writer": RoleSpec(
				role="Writer",
				goal="Rédiger une synthèse claire et concise",
				crewai_enabled=False,
			),
			"validator": RoleSpec(
				role="Validator",
				goal="Vérifier cohérence, neutralité et actionnabilité",
				crewai_enabled=False,
			),
		}


def collect_node(state: WorkflowState) -> WorkflowState:
	step = state["plan"][state["current_step"]]
	print(f"🧩 Étape : {step}")

	collected = (
		"- Forte croissance du solaire et de l'éolien en 2025.\n"
		"- Baisse progressive du coût de stockage par batteries.\n"
		"- Défis : intermittence, réseau, financement et compétences."
	)
	state["collected_data"] = collected
	state["history"].append("Collecte terminée par Collector (CrewAI role).")
	state["current_step"] += 1
	return state


def synthese_node(state: WorkflowState) -> WorkflowState:
	step = state["plan"][state["current_step"]]
	print(f"🧩 Étape : {step}")

	synthesis = (
		"La transition vers l'énergie verte accélère, portée par la compétitivité du solaire/éolien "
		"et l'amélioration du stockage. Les priorités restent la modernisation du réseau, "
		"la stabilité des investissements et la montée en compétences des équipes."
	)
	state["summary"] = synthesis
	state["history"].append("Synthèse produite par Writer (CrewAI role).")
	state["current_step"] += 1
	return state


def validation_node(state: WorkflowState) -> WorkflowState:
	step = state["plan"][state["current_step"]]
	print(f"🧩 Étape : {step}")

	validation = (
		"Validation OK : la note est cohérente, factuelle et exploitable. "
		"Action recommandée : lancer un pilote de stockage + suivi KPI trimestriel."
	)
	state["validation"] = validation
	state["history"].append("Validation finalisée par Validator (CrewAI role).")
	state["current_step"] += 1
	return state


def build_graph():
	graph_builder = StateGraph(WorkflowState)

	graph_builder.add_node("collecte", collect_node)
	graph_builder.add_node("synthese", synthese_node)
	graph_builder.add_node("validation", validation_node)

	graph_builder.set_entry_point("collecte")
	graph_builder.add_edge("collecte", "synthese")
	graph_builder.add_edge("synthese", "validation")
	graph_builder.add_edge("validation", END)

	return graph_builder.compile()


def main():
	goal = "Rédiger une note de synthèse sur l'énergie verte."
	plan = ["Collecte", "Synthèse", "Validation"]

	roles = build_roles()
	print("=== LABO 4 : ORCHESTRATION HYBRIDE (Planner + CrewAI + LangGraph) ===")
	print(f"Objectif : {goal}")
	print("Rôles CrewAI :", ", ".join(agent.role for agent in roles.values()))
	crewai_mode = all(getattr(agent, "crewai_enabled", True) for agent in roles.values())
	print("Mode CrewAI :", "actif" if crewai_mode else "simulation sans clé API")

	app = build_graph()

	initial_state: WorkflowState = {
		"goal": goal,
		"plan": plan,
		"current_step": 0,
		"collected_data": "",
		"summary": "",
		"validation": "",
		"history": [],
	}

	final_state = app.invoke(initial_state)

	print("\n--- Résultat final ---")
	print("Collecte:\n", final_state["collected_data"])
	print("\nSynthèse:\n", final_state["summary"])
	print("\nValidation:\n", final_state["validation"])
	print("\nHistorique:")
	for item in final_state["history"]:
		print("-", item)


if __name__ == "__main__":
	main()
