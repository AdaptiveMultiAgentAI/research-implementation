"""
schema_planner.py
-----------------
Stage 2 of the pipeline.
Takes a RequirementSpec and returns a SchemaSpec: the final list of fields
the generator will produce, along with their type descriptors.

The schema (fields + relationships + id_prefix) was already designed by
Gemini in Stage 1 (pipeline/llm_engine.py, called from
requirement_analyzer.analyze()) and is carried on RequirementSpec.llm_schema.
This stage simply unpacks and finalises it into the SchemaSpec object that
every downstream stage (distribution_planner, generator, relationship_engine,
validator, reporter, exporter) already knows how to consume — none of those
files needed to change.
"""

import dataclasses
from typing import List, Dict, Any
from pipeline.requirement_analyzer import RequirementSpec


@dataclasses.dataclass
class SchemaSpec:
    fields: List[Dict[str, Any]]      # ordered list of field descriptors
    template_used: str                 # "llm:<domain_key>"
    entity: str
    location: str
    record_count: int
    relationships: list                # from the LLM-designed schema
    id_prefix: str
    notes: list


def plan(spec: RequirementSpec) -> SchemaSpec:
    # sourcery skip: merge-list-append, merge-list-appends-into-extend, move-assign-in-block
    notes = []
    schema = spec.llm_schema

    fields = [dict(f) for f in schema["fields"]]          # copy so edits don't mutate the source
    relationships = list(schema.get("relationships", []))
    id_prefix = schema.get("id_prefix", "REC")
    template_used = f"llm:{spec.domain_key}"

    notes.append(f"Schema designed by Gemini for domain '{spec.domain_key}' (no template used).")
    notes.append(f"{len(fields)} fields, {len(relationships)} relationships generated.")

    return SchemaSpec(
        fields=fields,
        template_used=template_used,
        entity=spec.entity,
        location=spec.location,
        record_count=spec.record_count,
        relationships=relationships,
        id_prefix=id_prefix,
        notes=notes,
    )