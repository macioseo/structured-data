# -*- coding: utf-8 -*-
"""
Enterprise Schema.org 30.1 Universal Validator
Valida conformidade estrita com Schema.org v30.1, Google Rich Results e Merchant Listings.
"""

import json
import os
import re
import sys

def validate_schema_file(schema_path, vocab_path=None):
    if not vocab_path:
        vocab_path = r"schemaorg-main\data\releases\30.1\schemaorg-current-https.jsonld"
    
    if not os.path.exists(vocab_path):
        print(f"[ERRO] Vocabulário não encontrado em {vocab_path}")
        return False, ["Vocabulário ausente"]

    with open(vocab_path, "r", encoding="utf-8") as f:
        vocab_data = json.load(f)

    valid_types = set()
    valid_props = set()
    for node in vocab_data.get("@graph", []):
        nid = node.get("@id", "").replace("schema:", "").replace("https://schema.org/", "").replace("http://schema.org/", "")
        types = node.get("@type", [])
        if isinstance(types, str):
            types = [types]
        if "rdfs:Class" in types:
            valid_types.add(nid)
        if "rdf:Property" in types:
            valid_props.add(nid)

    with open(schema_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    errors = []
    warnings = []
    declared_ids = set()
    referenced_ids = set()
    product_nodes = []

    def walk(node):
        if isinstance(node, dict):
            if "@id" in node:
                declared_ids.add(node["@id"])
            if "@type" in node:
                t = node["@type"]
                types = [t] if isinstance(t, str) else t
                for ty in types:
                    if ty not in valid_types:
                        errors.append(f"Tipo inválido em 30.1: {ty}")
                    if ty == "Product":
                        product_nodes.append(node)
                        if "operatingSystem" in node:
                            errors.append("operatingSystem na raiz de Product (violação 30.1).")
                        mfg = node.get("manufacturer")
                        if isinstance(mfg, dict) and "@type" in mfg and mfg["@type"] != "Organization":
                            errors.append(f"manufacturer deve ser Organization, encontrado: {mfg.get('@type')}")
                        if not node.get("image"):
                            errors.append("Product sem campo image.")
                        if "inProductGroupWithID" in node and not isinstance(node["inProductGroupWithID"], str):
                            errors.append("inProductGroupWithID deve ser uma string literal (Text).")
                        if "isVariantOf" in node and not (isinstance(node["isVariantOf"], dict) and "@id" in node["isVariantOf"]):
                            errors.append("isVariantOf deve referenciar o ProductGroup via @id.")
                    if ty == "WarrantyPromise":
                        if "warrantyScope" in node:
                            errors.append("WarrantyPromise usando warrantyScope de texto.")
                        dow = node.get("durationOfWarranty")
                        if not isinstance(dow, dict) or dow.get("@type") != "QuantitativeValue":
                            errors.append(f"durationOfWarranty deve ser QuantitativeValue, encontrado: {dow}")
                    if ty == "ProductModel":
                        if "predecessorOf" in node:
                            pref = node["predecessorOf"]
                            if isinstance(pref, dict) and "@id" in pref and "#product" in pref["@id"] and not "#model" in pref["@id"]:
                                errors.append(f"predecessorOf aponta para Product em vez de ProductModel: {pref['@id']}")
                    if ty == "EnergyConsumptionDetails":
                        e_cat = str(node.get("hasEnergyEfficiencyCategory", ""))
                        if not "EUEnergyEfficiencyCategory" in e_cat:
                            errors.append(f"hasEnergyEfficiencyCategory deve usar enumeração EUEnergyEfficiencyCategory: {e_cat}")
                    if ty == "OfferShippingDetails":
                        if "deliveryTime" not in node:
                            warnings.append("OfferShippingDetails sem deliveryTime.")
                    if ty == "MerchantReturnPolicy":
                        if "returnMethod" not in node:
                            warnings.append("MerchantReturnPolicy sem returnMethod.")
                    if ty == "Review":
                        dp = node.get("datePublished", "")
                        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(dp)):
                            errors.append(f"Review com data fora do padrão ISO 8601 (YYYY-MM-DD): {dp}")

            for k, v in node.items():
                if k.startswith("@"):
                    continue
                if k not in valid_props:
                    errors.append(f"Propriedade inválida em 30.1: '{k}' sob nó {node.get('@type', 'Sem tipo')}")
                if isinstance(v, dict) and len(v) == 1 and "@id" in v:
                    referenced_ids.add(v["@id"])
                elif isinstance(v, list):
                    for item in v:
                        if isinstance(item, dict) and len(item) == 1 and "@id" in item:
                            referenced_ids.add(item["@id"])
                        else:
                            walk(item)
                else:
                    walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    for n in data.get("@graph", []):
        walk(n)

    # Validar Single Product (se for página de PDP)
    if product_nodes and len(product_nodes) > 1:
        errors.append(f"Regra de Single Product violada: {len(product_nodes)} nós @type Product encontrados!")

    orphans = [r for r in referenced_ids if r not in declared_ids and not r.startswith("http")]
    if orphans:
        errors.append(f"IDs órfãos encontrados: {orphans}")

    is_valid = len(errors) == 0
    return is_valid, errors, warnings

if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        ok, errs, warns = validate_schema_file(path)
        print(f"Resultado para {path}: {'APROVADO' if ok else 'REPROVADO'}")
        for e in errs:
            print(" [ERRO]", e)
        for w in warns:
            print(" [AVISO]", w)
        sys.exit(0 if ok else 1)
    else:
        print("Uso: python validate_schema.py <caminho_do_arquivo.jsonld>")
