
pattern_schema = {
    "type": "OBJECT",
    "properties": {
        "project_name": {
            "type": "STRING",
            "nullable": True
        },

        "materials": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "name": {"type": "STRING"},
                    "details": {
                        "type": "STRING",
                        "nullable": True
                    },
                    "status": {
                        "type": "STRING",
                        "enum": ["confirmed", "inferred", "unknown"]
                    }
                },
                "required": ["name", "details", "status"]
            }
        },

        "parts": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "name": {"type": "STRING"},

                    "instructions": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },

                    "rounds": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "round_number": {"type": "INTEGER"},
                                "instructions": {
                                    "type": "STRING",
                                    "nullable": True
                                },
                                "stitch_count": {
                                    "type": "INTEGER",
                                    "nullable": True
                                },
                                "status": {
                                    "type": "STRING",
                                    "enum": [
                                        "confirmed",
                                        "inferred",
                                        "unknown"
                                    ]
                                }
                            },
                            "required": [
                                "round_number",
                                "instructions",
                                "stitch_count",
                                "status"
                            ]
                        }
                    }
                },
                "required": ["name", "instructions", "rounds"]
            }
        },

        "notes": {
            "type": "ARRAY",
            "items": {"type": "STRING"}
        }
    },

    "required": [
        "project_name",
        "materials",
        "parts",
        "notes"
    ]
}
