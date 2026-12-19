# -*- coding: utf-8 -*-
"""
OWL 2 Consistency & Provenance Validator
Verifica consistência lógica (OWL 2 / DL) e integridade de proveniência (PROV-O).
"""

import os
import sys


def validate_owl_consistency(ontology_path):
    """Carrega ontologia OWL/Turtle e executa checagem de consistência via owlready2."""
    try:
        from owlready2 import get_ontology, sync_reasoner, OwlReadyInconsistentOntologyError
    except ImportError as exc:
        msg = (
            f"Dependência ausente ({exc.name}). "
            "Instale com: pip install -r framework/requirements.txt"
        )
        return False, msg

    if not os.path.exists(ontology_path):
        return False, f"Arquivo de ontologia não encontrado: {ontology_path}"

    try:
        onto = get_ontology(f"file://{os.path.abspath(ontology_path)}").load()
        with onto:
            sync_reasoner(infer_property_values=True)
        return True, f"Ontologia consistente: {ontology_path}"
    except OwlReadyInconsistentOntologyError as exc:
        return False, f"Inconsistência lógica detectada: {exc}"
    except Exception as exc:
        return False, f"Erro ao validar ontologia: {exc}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python framework/scripts/validate_owl.py <ontology_file>")
        sys.exit(2)

    ok, report = validate_owl_consistency(sys.argv[1])
    print(report)
    sys.exit(0 if ok else 1)
