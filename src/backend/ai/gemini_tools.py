tools = [
    {
        "function_declarations": [
            {
                "name": "extract_text_from_resume",
                "description": "Extract text from base64 resume file.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_base64": {
                            "type": "string",
                            "description": "Base64 encoded resume file"
                        }
                    },
                    "required": ["file_base64"]
                }
            },
            {
                "name": "score_resume",
                "description": "Score resume vs job description.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "resume_text": {
                            "type": "string"
                        },
                        "job_description": {
                            "type": "string"
                        }
                    },
                    "required": ["resume_text", "job_description"]
                }
            },
            {
                "name": "rank_candidates",
                "description": "Sort candidates by score.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "candidates": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "name": {"type": "string"},
                                    "score": {"type": "number"}
                                },
                                "required": ["name", "score"]
                            }
                        }
                    },
                    "required": ["candidates"]
                }
            }
        ]
    }
]
