# game_data.py
# Canonical story + task definitions
# No scoring or validation yet — data only

# ============================================
# EVIDENCE REGISTRY (GLOBAL)
# ============================================

EVIDENCE_REGISTRY = {
    "VPN_EXFIL_LOG": {
        "title": "VPN Exfiltration Log",
        "description": "Outbound VPN session showing sustained encrypted data transfer outside business hours."
    },
    "FILE_EXPORT_CORE": {
        "title": "Bulk File Export Record",
        "description": "Internal fileserver logs indicate a bulk export operation targeting finance directories."
    },
    "ENDPOINT_OVERRIDE": {
        "title": "Endpoint Safeguard Override",
        "description": "Endpoint activity indicating manual suppression of safety safeguards."
    },
    "CCTV_EDIT_LOG": {
        "title": "CCTV Edit Log",
        "description": "Metadata indicates CCTV footage was trimmed and re-encoded post-recording."
    },
    "FIRMWARE_HOTFIX": {
        "title": "Firmware HOTFIX_41",
        "description": "Emergency firmware patch applied without peer review or rollback support."
    },
    "NEURAL_TELEMETRY": {
        "title": "Neural Telemetry Failure",
        "description": "Telemetry mismatch between neural load and system-reported activity."
    },
    "BADGE_MOVEMENT": {
        "title": "Badge Movement Record",
        "description": "RFID badge logs show impossible movement timelines across secured zones."
    },
    "HYBRID_AUTOPSY": {
        "title": "Hybrid Autopsy Report",
        "description": "Combined biological and implant analysis indicating artificial neural overload."
    },
    "CHAIN_CUSTODY": {
        "title": "Chain of Custody Break",
        "description": "Multiple evidence handoffs occurred without documented authorization."
    },
    "NARRATIVE_DRAFTS": {
        "title": "Narrative Control Drafts",
        "description": "Internal communications shaping a pre-approved incident narrative."
    },
    "SYSTEMIC_SYNTHESIS": {
        "title": "Systemic Failure Synthesis",
        "description": "Cross-domain evidence proving coordinated failure rather than isolated error."
    }
}

# ============================================
# TASK DEFINITIONS
# ============================================

TASKS = {

    # ================== ROUND 1 : INCIDENT ANALYSIS ==================

    "R1_T1": {
        "round": 1,
        "title": "Data Theft Logs",
        "description": "Initial internal reports claim a clean insider data theft. Verify whether the system logs support this narrative.",
        "time": 20,

        "content": [
            {
                "title": "auth_vpn.log",
                "body": [
                    "[22:14] VPN login from IP 91.203.xx.xx",
                    "[22:16] Session privilege escalated",
                    "[22:48] Sustained outbound traffic spike"
                ]
            },
            {
                "title": "fileserver_access.log",
                "body": [
                    "[22:20] Directory /finance/Q4 accessed",
                    "[22:21] 1243 files read",
                    "[22:29] Bulk export initiated"
                ]
            },
            {
                "title": "endpoint_activity.txt",
                "body": [
                    "Local endpoint safeguards disabled",
                    "Manual override flag detected"
                ]
            },
            {
                "title": "hr_finance_summary.pdf",
                "body": [
                    "Rishab Sen – Level 4 financial access",
                    "Authorized for after-hours review"
                ]
            }
        ],

        "questions": [
            {
                "id": "actor",
                "text": "Who is believed to have exfiltrated the data?",
                "type": "select",
                "options": ["Rishab Sen", "Unknown External Actor", "Automated Process"]
            },
            {
                "id": "method",
                "text": "What was the data exfiltration method?",
                "type": "text"
            },
            {
                "id": "intent",
                "text": "Does the activity appear intentional or automated?",
                "type": "select",
                "options": ["Intentional", "Automated"]
            }
        ],

        "pre_unlocked_evidence": [
            "VPN_EXFIL_LOG",
            "FILE_EXPORT_CORE",
            "ENDPOINT_OVERRIDE"
        ],
        "unlocks_evidence": ["CCTV_EDIT_LOG"]
    },

    "R1_T2": {
        "round": 1,
        "title": "CCTV Reconstruction",
        "description": "Security footage appears intact at first glance. Reconstruct the timeline and identify inconsistencies.",
        "time": 25,

        "content": [
            {
                "title": "camera_3_feed.mp4 (audit)",
                "body": [
                    "Playback resumes at 22:32",
                    "Frame discontinuity detected",
                    "Missing 90 seconds of footage"
                ]
            },
            {
                "title": "dvr_audit.log",
                "body": [
                    "Manual re-encode detected",
                    "Checksum mismatch"
                ]
            }
        ],

        "questions": [
            {
                "id": "altered",
                "text": "Was the CCTV footage altered?",
                "type": "select",
                "options": ["Yes", "No"]
            },
            {
                "id": "window",
                "text": "Which time window shows inconsistency?",
                "type": "text"
            }
        ],

        "pre_unlocked_evidence": ["CCTV_EDIT_LOG"],
        "unlocks_evidence": ["FIRMWARE_HOTFIX"]
    },

    "R1_T3": {
        "round": 1,
        "title": "Code Audit",
        "description": "Review deployed code changes to determine whether safeguards were intentionally bypassed.",
        "time": 25,

        "content": [
            {
                "title": "commit_diff.patch",
                "body": [
                    "Safety validation function commented out",
                    "Failsafe rollback disabled"
                ]
            }
        ],

        "questions": [
            {
                "id": "patch_type",
                "text": "Was this a safety patch or a risk bypass?",
                "type": "select",
                "options": ["Safety Patch", "Risk Bypass"]
            }
        ],

        "pre_unlocked_evidence": ["FIRMWARE_HOTFIX"],
        "unlocks_evidence": ["NEURAL_TELEMETRY"]
    },

    "R1_T4": {
        "round": 1,
        "title": "Chip Telemetry",
        "description": "Analyze neural chip telemetry and reconcile it with system activity.",
        "time": 25,

        "content": [
            {
                "title": "telemetry_dump.bin",
                "body": [
                    "Neural load spike at 22:41",
                    "No corresponding system alert triggered"
                ]
            }
        ],

        "questions": [
            {
                "id": "mismatch",
                "text": "Is there a telemetry mismatch?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": ["NEURAL_TELEMETRY"],
        "unlocks_evidence": ["BADGE_MOVEMENT"]
    },

    "R1_T5": {
        "round": 1,
        "title": "Movement Forensics",
        "description": "Correlate physical movement records with the reconstructed timeline.",
        "time": 20,

        "content": [
            {
                "title": "badge_log.csv",
                "body": [
                    "Zone A → Zone D in 14 seconds",
                    "Transition exceeds physical constraints"
                ]
            }
        ],

        "questions": [
            {
                "id": "validity",
                "text": "Are badge movement logs reliable?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": ["BADGE_MOVEMENT"],
        "unlocks_evidence": ["HYBRID_AUTOPSY"]
    },

    # ================== ROUND 2 : SYSTEMIC FAILURE ==================

    "R2_T1": {
        "round": 2,
        "title": "Hybrid Autopsy",
        "description": "Review the hybrid autopsy to determine cause of death.",
        "time": 30,

        "content": [
            {
                "title": "hybrid_autopsy.pdf",
                "body": [
                    "Neural overload confirmed",
                    "Implant feedback loop detected",
                    "Cause of death inconsistent with official report"
                ]
            }
        ],

        "questions": [
            {
                "id": "cause",
                "text": "Was death accidental or induced?",
                "type": "select",
                "options": ["Accidental", "Induced"]
            }
        ],

        "pre_unlocked_evidence": ["HYBRID_AUTOPSY"],
        "unlocks_evidence": ["CHAIN_CUSTODY"]
    },

    "R2_T2": {
        "round": 2,
        "title": "Visual Walkthrough",
        "description": "Offline physical walkthrough contradicts CCTV narrative.",
        "time": 15,

        "content": [
            {
                "title": "walkthrough_notes.txt",
                "body": [
                    "Line of sight blocked at Camera 3",
                    "Blind spot not reflected in CCTV footage"
                ]
            }
        ],

        "questions": [
            {
                "id": "consistency",
                "text": "Does the walkthrough support the CCTV narrative?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": ["CCTV_EDIT_LOG"],
        "unlocks_evidence": []
    },

    "R2_T3": {
        "round": 2,
        "title": "Chain of Custody",
        "description": "Track evidence handling across departments.",
        "time": 20,

        "content": [
            {
                "title": "custody_record.log",
                "body": [
                    "Evidence transfer timestamp missing",
                    "Unauthorized access signature detected"
                ]
            }
        ],

        "questions": [
            {
                "id": "breach",
                "text": "Was the chain of custody broken?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": ["CHAIN_CUSTODY"],
        "unlocks_evidence": ["NARRATIVE_DRAFTS"]
    },

    "R2_T4": {
        "round": 2,
        "title": "Narrative Control Room",
        "description": "Analyze how the official incident narrative was constructed.",
        "time": 25,

        "content": [
            {
                "title": "narrative_drafts.docx",
                "body": [
                    "Early draft omits telemetry failure",
                    "Final draft removes insider access reference"
                ]
            }
        ],

        "questions": [
            {
                "id": "manipulation",
                "text": "Was the narrative intentionally shaped?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": ["NARRATIVE_DRAFTS"],
        "unlocks_evidence": []
    },

    "R2_T5": {
        "round": 2,
        "title": "Safety Override Auction",
        "description": "Participants unknowingly trade away safeguards for perceived gains.",
        "time": 20,

        "content": [
            {
                "title": "override_bids.log",
                "body": [
                    "Safeguard disabled for performance boost",
                    "Risk impact undisclosed to bidders"
                ]
            }
        ],

        "questions": [
            {
                "id": "consent",
                "text": "Were participants informed of the risks?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": [],
        "unlocks_evidence": []
    },

    "R2_T6": {
        "round": 2,
        "title": "Evidence Board",
        "description": "Synthesize all evidence and identify systemic failure.",
        "time": 30,

        "content": [
            {
                "title": "systemic_summary.txt",
                "body": [
                    "Failure distributed across policy, tech, and oversight",
                    "No single point of blame identified"
                ]
            }
        ],

        "questions": [
            {
                "id": "failure",
                "text": "Was the incident caused by systemic failure?",
                "type": "select",
                "options": ["Yes", "No"]
            }
        ],

        "pre_unlocked_evidence": [],
        "unlocks_evidence": ["SYSTEMIC_SYNTHESIS"]
    }
}


# ============================================
# TASK ORDER (STRICT)
# ============================================

TASK_ORDER = [
    "R1_T1", "R1_T2", "R1_T3", "R1_T4", "R1_T5",
    "R2_T1", "R2_T2", "R2_T3", "R2_T4", "R2_T5", "R2_T6"
]

GHOST_KNOWLEDGE = [

    # ================= ENDPOINT =================
    {
        "intents": [
            "endpoint safeguard override",
            "endpoint safeguard overridden",
            "safeguard overridden",
            "endpoint protection disabled",
            "endpoint override"
        ],
        "requires": ["EVID_ENDPOINT_OVERRIDE"],
        "response": (
            "Manual safeguard suppression is rare. "
            "Such actions typically require elevated privileges "
            "and leave inconsistent rollback traces."
        )
    },

    # ================= VPN / NETWORK =================
    {
        "intents": [
            "vpn exfiltration",
            "vpn access",
            "remote vpn login",
            "vpn tunnel used",
            "network exfiltration"
        ],
        "requires": ["EVID_VPN_LOG"],
        "response": (
            "Encrypted tunnels obscure payload inspection. "
            "Access timing and session duration provide stronger indicators than content."
        )
    },

    # ================= FILE EXPORT =================
    {
        "intents": [
            "bulk file export",
            "file exfiltration",
            "data export",
            "mass file transfer",
            "large file access"
        ],
        "requires": ["EVID_FILE_EXPORT"],
        "response": (
            "High-volume file operations during off-hours are anomalous. "
            "Automation produces consistent patterns; manual actions do not."
        )
    },

    # ================= CCTV =================
    {
        "intents": [
            "cctv altered",
            "cctv edited",
            "footage altered",
            "video manipulation",
            "cctv reconstruction"
        ],
        "requires": ["EVID_CCTV_EDIT"],
        "response": (
            "Video streams may appear intact after timeline edits. "
            "Audit logs are more reliable than visual footage."
        )
    },

    # ================= FIRMWARE / TELEMETRY =================
    {
        "intents": [
            "firmware mismatch",
            "telemetry failure",
            "neural telemetry",
            "sensor anomaly",
            "hotfix applied"
        ],
        "requires": ["EVID_FIRMWARE_MISMATCH"],
        "response": (
            "Firmware inconsistencies can suppress automated shutdowns. "
            "Such behavior is atypical during stable operations."
        )
    },

    # ================= BADGE / PHYSICAL ACCESS =================
    {
        "intents": [
            "badge movement",
            "physical access",
            "badge log",
            "unauthorized entry"
        ],
        "requires": ["EVID_BADGE_LOG"],
        "response": (
            "Physical access records often conflict with digital timelines. "
            "Discrepancies warrant closer examination."
        )
    },

    # ================= INTENT / AUTOMATION =================
    {
        "intents": [
            "intentional or automated",
            "manual or automated",
            "human involvement",
            "automation involved"
        ],
        "requires": ["EVID_ENDPOINT_OVERRIDE", "EVID_FILE_EXPORT"],
        "response": (
            "Manual actions introduce irregular timing. "
            "Automated processes exhibit predictable execution patterns."
        )
    },

    # ================= COVER-UP / NARRATIVE =================
    {
        "intents": [
            "cover up",
            "narrative control",
            "evidence manipulation",
            "data sanitized"
        ],
        "requires": ["EVID_CCTV_EDIT", "EVID_ENDPOINT_OVERRIDE"],
        "response": (
            "Narrative alignment often follows incident containment. "
            "Primary artifacts are altered before summaries."
        )
    },

    # ================= FINAL SYNTHESIS =================
    {
        "intents": [
            "systemic failure",
            "root cause",
            "what really happened",
            "full picture"
        ],
        "requires": [
            "EVID_VPN_LOG",
            "EVID_FILE_EXPORT",
            "EVID_ENDPOINT_OVERRIDE",
            "EVID_CCTV_EDIT"
        ],
        "response": (
            "No single artifact explains the incident. "
            "Only correlated analysis reveals systemic failure."
        )
    }
]

GHOST_LOCKED_RESPONSE = (
    "Access to this information is restricted. "
    "Relevant artifacts have not yet been cleared for review."
)

GHOST_DEFAULT_RESPONSE = (
    "Query logged. "
    "No verified inference can be generated from available data."
)