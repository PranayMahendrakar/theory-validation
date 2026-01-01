#!/usr/bin/env python3
"""
Autonomous Scientific Theory Validation Framework - Llama-Based Science AI
Designs critical experiments to efficiently test competing theories and resolve controversies
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
import json
from typing import List, Dict
from datetime import datetime

console = Console()

SCIENTIFIC_FIELDS = ["Physics", "Chemistry", "Biology", "Neuroscience", "Psychology",
                     "Economics", "Sociology", "Climate Science", "Medicine", "Ecology"]

EXPERIMENT_TYPES = ["Randomized Controlled Trial", "Natural Experiment", "Observational Study",
                    "Laboratory Experiment", "Field Experiment", "Computational Simulation",
                    "Meta-Analysis", "Longitudinal Study", "Cross-Sectional Study"]


class TheoryValidationFramework:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.theories_under_test = []
        self.experiment_designs = []
        self.validation_results = []
    
    def analyze_competing_theories(self, theories: List[str], domain: str) -> dict:
        prompt = f"""Analyze competing scientific theories to identify key differences for testing.

Theories: {json.dumps(theories)}
Scientific Domain: {domain}

Return JSON:
{{
    "analysis_summary": {{
        "domain": "{domain}",
        "theories_count": {len(theories)},
        "controversy_nature": "description of scientific disagreement"
    }},
    "theory_profiles": [
        {{
            "theory": "theory name",
            "core_claims": ["fundamental assertions"],
            "mechanisms": ["proposed mechanisms"],
            "predictions": ["testable predictions"],
            "supporting_evidence": ["existing support"],
            "weaknesses": ["known problems"],
            "proponents": ["key advocates"],
            "historical_context": "how theory emerged"
        }}
    ],
    "discriminating_predictions": [
        {{
            "prediction_area": "where theories differ",
            "theory_1_predicts": "prediction",
            "theory_2_predicts": "different prediction",
            "current_evidence": "what data says",
            "testability": "easy/moderate/difficult",
            "decisiveness": "would resolve controversy"
        }}
    ],
    "common_ground": {{
        "shared_assumptions": ["what all theories accept"],
        "agreed_evidence": ["evidence all accept"],
        "undisputed_phenomena": ["phenomena all explain"]
    }},
    "controversy_mapping": {{
        "empirical_disputes": ["factual disagreements"],
        "methodological_disputes": ["method disagreements"],
        "interpretive_disputes": ["meaning disagreements"],
        "value_disputes": ["priority disagreements"]
    }},
    "resolution_difficulty": {{
        "score": 65,
        "main_obstacles": ["barriers to resolution"],
        "timeline_estimate": "years to resolve"
    }},
    "crucial_experiments_needed": [
        {{
            "experiment_concept": "what to test",
            "discriminating_power": "high/medium/low",
            "feasibility": "current/near-term/long-term"
        }}
    ]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.theories_under_test.append(result)
        return result
    
    def design_crucial_experiment(self, theories: List[str], resources: dict) -> dict:
        prompt = f"""Design a crucial experiment to discriminate between competing theories.

Competing Theories: {theories}
Available Resources: {json.dumps(resources, indent=2)}

Return JSON:
{{
    "experiment_design": {{
        "title": "experiment name",
        "objective": "what it tests",
        "type": "experiment type",
        "discriminating_hypothesis": "what distinguishes theories"
    }},
    "theoretical_predictions": [
        {{
            "theory": "theory name",
            "prediction": "what theory predicts",
            "confidence": "how certain",
            "auxiliary_assumptions": ["additional assumptions needed"]
        }}
    ],
    "methodology": {{
        "design_type": "RCT/observational/etc",
        "independent_variables": ["manipulated variables"],
        "dependent_variables": ["measured outcomes"],
        "control_conditions": ["controls"],
        "sample_requirements": {{
            "size": "needed N",
            "characteristics": "sample criteria",
            "selection_method": "how to select"
        }},
        "procedure": ["step-by-step protocol"],
        "duration": "time required"
    }},
    "measurement": {{
        "instruments": ["measurement tools"],
        "operationalization": {{"construct": "how measured"}},
        "reliability_measures": ["ensuring consistency"],
        "validity_measures": ["ensuring accuracy"]
    }},
    "analysis_plan": {{
        "statistical_tests": ["planned analyses"],
        "decision_criteria": {{
            "support_theory_1": "what would support",
            "support_theory_2": "what would support",
            "inconclusive": "what would be unclear"
        }},
        "effect_size_threshold": "meaningful difference",
        "power_analysis": "statistical power"
    }},
    "potential_confounds": [
        {{
            "confound": "threat to validity",
            "mitigation": "how addressed"
        }}
    ],
    "resources_required": {{
        "budget": "estimated cost",
        "personnel": "team needed",
        "equipment": ["equipment needed"],
        "time": "total duration",
        "facilities": "space/facilities"
    }},
    "ethical_considerations": {{
        "risks": ["participant risks"],
        "safeguards": ["protective measures"],
        "consent_requirements": "informed consent",
        "review_needed": "IRB/ethics board"
    }},
    "expected_outcomes": {{
        "best_case": "ideal result",
        "worst_case": "problematic result",
        "most_likely": "expected result"
    }},
    "follow_up_experiments": ["contingent on results"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.experiment_designs.append(result)
        return result
    
    def evaluate_evidence(self, theory: str, evidence: str) -> dict:
        prompt = f"""Evaluate scientific evidence for/against a theory.

Theory: {theory}
Evidence:
{evidence}

Return JSON:
{{
    "evidence_evaluation": {{
        "theory": "{theory}",
        "evaluation_date": "{datetime.now().isoformat()}"
    }},
    "evidence_analysis": {{
        "evidence_type": "experimental/observational/theoretical",
        "quality_score": 75,
        "relevance_score": 80
    }},
    "support_assessment": {{
        "direction": "supports/undermines/neutral",
        "strength": "strong/moderate/weak",
        "confidence": 0.75
    }},
    "methodological_evaluation": {{
        "study_design": "assessment",
        "sample_adequacy": "adequate/inadequate",
        "measurement_validity": "high/medium/low",
        "statistical_appropriateness": "appropriate/inappropriate",
        "confound_control": "well-controlled/poorly-controlled"
    }},
    "replication_status": {{
        "replicated": true,
        "replication_attempts": "number",
        "replication_success_rate": "percentage",
        "replication_concerns": ["if any"]
    }},
    "alternative_explanations": [
        {{
            "explanation": "alternative interpretation",
            "plausibility": "high/medium/low",
            "how_to_rule_out": "additional test needed"
        }}
    ],
    "bayesian_update": {{
        "prior_probability": 0.50,
        "likelihood_ratio": 2.5,
        "posterior_probability": 0.71,
        "interpretation": "how beliefs should update"
    }},
    "remaining_uncertainties": ["what's still unclear"],
    "additional_evidence_needed": ["what would strengthen/weaken"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.validation_results.append(result)
        return result
    
    def resolve_controversy(self, controversy: str, evidence_base: List[str]) -> dict:
        prompt = f"""Propose a path to resolving a scientific controversy.

Controversy: {controversy}
Current Evidence Base: {json.dumps(evidence_base)}

Return JSON:
{{
    "controversy_summary": {{
        "description": "{controversy}",
        "duration": "how long ongoing",
        "stakes": "why it matters",
        "current_state": "where debate stands"
    }},
    "evidence_synthesis": {{
        "evidence_favoring_each_position": {{"position": ["evidence"]}},
        "evidence_quality_distribution": "most evidence is...",
        "gaps_in_evidence": ["what's missing"]
    }},
    "resolution_strategy": {{
        "approach": "experimental/theoretical/meta-analytic",
        "key_experiments": [
            {{
                "experiment": "description",
                "would_resolve_if": "what result resolves what",
                "feasibility": "timeline and cost"
            }}
        ],
        "theoretical_work_needed": ["theory development"],
        "data_collection_needed": ["new data"]
    }},
    "resolution_criteria": {{
        "what_counts_as_resolution": "definition",
        "consensus_threshold": "agreement needed",
        "evidence_threshold": "evidence quality needed"
    }},
    "obstacles_to_resolution": [
        {{
            "obstacle": "barrier",
            "type": "empirical/methodological/social",
            "overcoming_strategy": "how to address"
        }}
    ],
    "timeline": {{
        "optimistic": "best case years",
        "realistic": "expected years",
        "pessimistic": "worst case years"
    }},
    "stakeholder_map": {{
        "key_researchers": ["who matters"],
        "funding_bodies": ["who funds"],
        "journals": ["where published"],
        "public_interest": "level of public concern"
    }},
    "recommendations": {{
        "for_researchers": ["what researchers should do"],
        "for_funders": ["what funders should prioritize"],
        "for_journals": ["publication practices"],
        "for_public": ["how public should view"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def generate_hypothesis_network(self, theory: str) -> dict:
        prompt = f"""Generate a network of testable hypotheses from a theory.

Theory: {theory}

Return JSON:
{{
    "theory": "{theory}",
    "hypothesis_network": {{
        "core_hypotheses": [
            {{
                "hypothesis": "H1: statement",
                "derivation": "how derived from theory",
                "testability": "easily/moderately/difficult testable",
                "importance": "central/peripheral",
                "tested_status": "tested/untested"
            }}
        ],
        "auxiliary_hypotheses": [
            {{
                "hypothesis": "statement",
                "role": "enables testing of...",
                "independence": "how independent from core"
            }}
        ],
        "derived_predictions": [
            {{
                "prediction": "specific prediction",
                "conditions": "under what conditions",
                "precision": "how precise",
                "novel": "predicted before observed?"
            }}
        ]
    }},
    "hypothesis_relationships": {{
        "dependencies": [["H1", "H2"]],
        "conflicts": [["H3", "H4"]],
        "supports": [["H1", "H5"]]
    }},
    "testing_priorities": [
        {{
            "hypothesis": "which to test",
            "priority_rank": 1,
            "rationale": "why test first",
            "impact_if_falsified": "what happens if wrong"
        }}
    ],
    "falsification_map": {{
        "what_would_falsify_theory": ["fatal observations"],
        "what_would_weaken_theory": ["problematic observations"],
        "immunization_concerns": ["ways theory avoids falsification"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def meta_analysis_design(self, research_question: str, studies: List[str]) -> dict:
        prompt = f"""Design a meta-analysis to synthesize evidence.

Research Question: {research_question}
Available Studies: {json.dumps(studies)}

Return JSON:
{{
    "meta_analysis_design": {{
        "research_question": "{research_question}",
        "objective": "what we'll learn"
    }},
    "inclusion_criteria": {{
        "study_designs": ["acceptable designs"],
        "populations": ["included populations"],
        "interventions": ["included interventions"],
        "outcomes": ["included outcomes"],
        "timeframe": "publication dates",
        "languages": ["included languages"]
    }},
    "search_strategy": {{
        "databases": ["databases to search"],
        "search_terms": ["key terms"],
        "grey_literature": "how to find unpublished",
        "forward_backward_search": "citation searching"
    }},
    "quality_assessment": {{
        "tool": "assessment tool to use",
        "criteria": ["quality criteria"],
        "handling_low_quality": "include/exclude/sensitivity"
    }},
    "data_extraction": {{
        "extracted_variables": ["what to extract"],
        "effect_size_calculation": "how to calculate",
        "missing_data_handling": "approach"
    }},
    "analysis_plan": {{
        "pooling_method": "fixed/random effects",
        "heterogeneity_assessment": "I², Q statistic",
        "subgroup_analyses": ["planned subgroups"],
        "sensitivity_analyses": ["planned sensitivity tests"],
        "publication_bias": "funnel plot, trim-fill"
    }},
    "expected_challenges": [
        {{
            "challenge": "anticipated problem",
            "mitigation": "how to address"
        }}
    ],
    "reporting": {{
        "guideline": "PRISMA",
        "registration": "PROSPERO",
        "transparency": "data sharing plan"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_menu():
    table = Table(title="🔬 Autonomous Scientific Theory Validation", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Analyze Theories", "Compare competing theories")
    table.add_row("2", "Design Experiment", "Create crucial experiment")
    table.add_row("3", "Evaluate Evidence", "Assess evidence quality")
    table.add_row("4", "Resolve Controversy", "Path to resolution")
    table.add_row("5", "Hypothesis Network", "Generate testable hypotheses")
    table.add_row("6", "Meta-Analysis", "Design evidence synthesis")
    table.add_row("7", "View Fields", "List scientific fields")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]🔬 Autonomous Scientific Theory Validation Framework[/bold blue]\n"
        "[green]AI-Powered Experiment Design for Scientific Progress[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    framework = TheoryValidationFramework()
    
    while True:
        display_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Advance science through rigorous testing! 🔬[/yellow]")
            break
        
        elif choice == "7":
            console.print("\n[bold]Scientific Fields:[/bold]")
            for field in SCIENTIFIC_FIELDS:
                console.print(f"  • {field}")
            continue
        
        with console.status("[bold green]Analyzing scientific theories..."):
            if choice == "1":
                theories = Prompt.ask("Competing theories (comma-separated)").split(",")
                domain = Prompt.ask("Scientific domain", default="Physics")
                result = framework.analyze_competing_theories([t.strip() for t in theories], domain)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="⚖️ Theory Analysis"))
            
            elif choice == "2":
                theories = Prompt.ask("Theories to test (comma-separated)").split(",")
                resources = {
                    "budget": Prompt.ask("Budget", default="$500,000"),
                    "timeline": Prompt.ask("Timeline", default="2 years"),
                    "facilities": Prompt.ask("Available facilities", default="university lab")
                }
                result = framework.design_crucial_experiment([t.strip() for t in theories], resources)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🧪 Experiment Design"))
            
            elif choice == "3":
                theory = Prompt.ask("Theory to evaluate")
                evidence = Prompt.ask("Evidence summary")
                result = framework.evaluate_evidence(theory, evidence)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="📊 Evidence Evaluation"))
            
            elif choice == "4":
                controversy = Prompt.ask("Scientific controversy")
                evidence = Prompt.ask("Key evidence (comma-separated)").split(",")
                result = framework.resolve_controversy(controversy, evidence)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🎯 Resolution Strategy"))
            
            elif choice == "5":
                theory = Prompt.ask("Theory to analyze")
                result = framework.generate_hypothesis_network(theory)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🔗 Hypothesis Network"))
            
            elif choice == "6":
                question = Prompt.ask("Research question")
                studies = Prompt.ask("Available studies (comma-separated)").split(",")
                result = framework.meta_analysis_design(question, studies)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="📚 Meta-Analysis Design"))
        
        console.print("\n" + "="*60)


if __name__ == "__main__":
    main()
