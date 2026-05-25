## Final Analysis

The decrypted dataset resembles operational API telemetry with strong signs of authentication failures, rate limiting, and backend instability. I observed repeated 401, 429, 500, and 503 responses across endpoints like auth/login, products, and webhooks, suggesting stress conditions or intentionally simulated production instability.

The user segments also appear behaviorally distinct. Free-tier traffic generated many rate-limited responses, while enterprise traffic showed more server-side failures, which may imply differentiated infrastructure routing or prioritization.

From a systems perspective, the puzzle itself layered Base64 encoding, RSA encryption, PKCS1_v1_5 decryption behavior, and positional pattern extraction, combining backend engineering, cryptography, and analytical reasoning into a single workflow.

# SE Assessment Project

## Overview

This project is a solution for the SE Assessment puzzle platform.

The assessment involved:

- API exploration
- Authentication handling
- Dataset retrieval
- Pagination and integrity verification
- Base64 decoding
- RSA cryptography analysis
- Bulk decryption of encrypted records
- Hidden pattern extraction
- Qualitative data analysis

The project was implemented using Python.

---

# Project Structure

```txt
assessment-project/
│
├── api/
│   ├── auth.py
│   └── client.py
│
├── layers/
│   ├── layer1.py
│   ├── layer2.py
│   ├── layer3.py
│   └── layer4.py
│
├── utils/
│   ├── hashing.py
│   ├── logger.py
│   └── save_data.py
│
├── responses/
├── output/
├── challenges/
│
├── main.py
├── config.py
├── decrypt_data.py
├── extract_answer.py
├── analyze_hidden.py
├── private.pem
├── requirements.txt
├── FINAL_ANALYSIS.txt
└── README.md