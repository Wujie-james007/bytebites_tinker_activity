# ByteBites Tinker Activity

A Python OOP project modeling the backend of a campus food ordering app. Built as part of CodePath AI110, Week 3.

## TF Summary

The core concept students needed to understand in this activity is how to translate a vague natural-language feature request into a precise object-oriented design using only the data objects the spec actually describes — nothing more and nothing less. Students most often struggled at the UML refinement step, where they had to critically evaluate AI-generated diagrams that introduced plausible but spec-inconsistent classes like `OrderHistory` or methods like `apply_discount()` that were never requested. AI was genuinely helpful for scaffolding boilerplate class structure and generating Mermaid diagram syntax quickly, but it was frequently misleading when it over-generalized from real-world food app patterns rather than staying anchored to the specific feature request. The custom Copilot agent proved its value exactly here: encoding the four-class constraint as a "house rule" visibly narrowed the AI's output and made subsequent suggestions more immediately usable. When guiding a student who accepted all AI suggestions uncritically, I would ask them to point to the line in the spec that justifies each class and method, which forces them to evaluate AI output against a concrete source of truth rather than treating it as authoritative.

## Project Structure

```
bytebites_tinker_activity/
├── .github/agents/bytebites_design_agent.md  ← Custom Copilot agent definition
├── bytebites_spec.md                          ← Feature request + candidate classes
├── draft_from_copilot.md                      ← First AI UML draft (over-engineered)
├── bytebites_design.md                        ← Final refined UML diagram
├── models.py                                  ← Four core Python classes
└── test_bytebites.py                          ← pytest test suite (6 tests)
```

## Running the Code

```bash
# Smoke test / scenario demo
python models.py

# Full test suite
python -m pytest test_bytebites.py -v
```
