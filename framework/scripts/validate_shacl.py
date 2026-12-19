# -*- coding: utf-8 -*-
"""
SHACL Closed-World Validator
Valida grafos RDF/JSON-LD contra shapes SHACL (ex.: framework/ontology/base-shapes.ttl).
"""

import os
import sys


def validate_shacl(data_path, shapes_path=None):
    """Executa validação SHACL via pyshacl e retorna (conforms, report_text)."""
    try:
        from pyshacl import validate
        from rdflib import Graph
    except ImportError as exc:
        msg = (
            f"Dependência ausente ({exc.name}). "
            "Instale com: pip install -r framework/requirements.txt"
        )
        return False, msg

    if not shapes_path:
        shapes_path = os.path.join("framework", "ontology", "base-shapes.ttl")

    if not os.path.exists(data_path):
        return False, f"Arquivo de dados não encontrado: {data_path}"
    if not os.path.exists(shapes_path):
        return False, f"Arquivo de shapes SHACL não encontrado: {shapes_path}"

    data_graph = Graph().parse(data_path)
    shapes_graph = Graph().parse(shapes_path, format="turtle")

    conforms, _, results_text = validate(
        data_graph,
        shacl_graph=shapes_graph,
        inference="rdfs",
        abort_on_first=False,
    )
    return conforms, results_text


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python framework/scripts/validate_shacl.py <data_file> [shapes_file.ttl]")
        sys.exit(2)

    data_file = sys.argv[1]
    shapes_file = sys.argv[2] if len(sys.argv) > 2 else None
    ok, report = validate_shacl(data_file, shapes_file)
    print(report)
    sys.exit(0 if ok else 1)
