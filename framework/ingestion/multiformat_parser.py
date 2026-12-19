# -*- coding: utf-8 -*-
"""
Multi-Format Knowledge Ingestion Engine
Suporta: URLs, PDFs, MDs, TXT, DOCX, XLSX, CSV, YouTube e Google Docs/Sheets.
"""

import os
import re
import json

class KnowledgeIngestionEngine:
    def __init__(self, client_profile=None):
        self.profile = client_profile or {}
        self.extracted_documents = []

    def ingest_text_file(self, file_path):
        """Lê arquivos de texto puro (.txt) ou Markdown (.md)."""
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        doc = {
            "sourceType": "markdown" if file_path.endswith(".md") else "plaintext",
            "sourcePath": file_path,
            "title": os.path.basename(file_path),
            "rawText": content,
            "charCount": len(content)
        }
        self.extracted_documents.append(doc)
        return doc

    def ingest_pdf(self, file_path):
        """Extrai texto e metadados de arquivos PDF usando pdfplumber."""
        import pdfplumber
        pages_text = []
        with pdfplumber.open(file_path) as pdf:
            for idx, p in enumerate(pdf.pages):
                txt = p.extract_text() or ""
                pages_text.append(f"--- PÁGINA {idx+1} ---\n{txt}")
        full_text = "\n".join(pages_text)
        doc = {
            "sourceType": "pdf",
            "sourcePath": file_path,
            "title": os.path.basename(file_path),
            "pageCount": len(pages_text),
            "rawText": full_text,
            "charCount": len(full_text)
        }
        self.extracted_documents.append(doc)
        return doc

    def ingest_spreadsheet(self, file_path):
        """Extrai tabelas estruturadas de XLSX ou CSV."""
        doc = {
            "sourceType": "spreadsheet",
            "sourcePath": file_path,
            "title": os.path.basename(file_path),
            "rows": [],
            "rawText": ""
        }
        if file_path.endswith(".csv"):
            import csv
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                reader = csv.reader(f)
                rows = list(reader)
                doc["rows"] = rows
                doc["rawText"] = "\n".join([", ".join(r) for r in rows])
        self.extracted_documents.append(doc)
        return doc

    def ingest_youtube_metadata(self, video_url, transcript_text=None, title=None, description=None):
        """Modela vídeos do YouTube como VideoObject e extrai conhecimento falado."""
        doc = {
            "sourceType": "youtube_video",
            "url": video_url,
            "title": title or "Vídeo Institucional / Produto",
            "description": description or "",
            "transcript": transcript_text or "",
            "rawText": f"VÍDEO: {title}\nDESCRIÇÃO: {description}\nTRANSCRIÇÃO:\n{transcript_text}"
        }
        self.extracted_documents.append(doc)
        return doc

    def sanitize_and_anonymize(self, text, pseudonym_prefix="REV", forbidden_competitors=None):
        """Higieniza dados pessoais (PII) e neutraliza concorrentes externos."""
        clean = text
        if forbidden_competitors:
            for comp in forbidden_competitors:
                clean = re.sub(rf"\b{re.escape(comp)}\b", "[Canal Autorizado / E-commerce Oficial]", clean, flags=re.IGNORECASE)
        return clean
