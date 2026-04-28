---
id: p07_sr_api_documentation_quality_gemini
kind: scoring_rubric
title: API documentation quality rubric
version: 1.0.0
quality: null
tags: [stress-test, scoring_rubric, gemini]
test_meta:
  task_id: T04
  model: gemini-2.5-flash-lite
  mode: A
---

## API Documentation Quality Rubric

This rubric assesses the quality of API documentation, ensuring it is comprehensive, clear, and user-friendly for developers.

## Clarity and Conciseness

Effective API documentation should be easy to understand and free from jargon where possible. It must clearly explain the purpose and functionality of each API endpoint.

*   **Readability:** Is the language clear, concise, and free of ambiguity?
*   **Structure:** Is the information logically organized, allowing users to find what they need quickly?
*   **Terminology:** Is consistent terminology used throughout?

## Completeness and Accuracy

Documentation must cover all essential aspects of the API and be factually correct.

| Criterion             | Score (1-5) | Notes                                                              |
| :-------------------- | :---------- | :----------------------------------------------------------------- |
| Endpoint Coverage     |             | All public endpoints are documented.                               |
| Parameter Descriptions|             | All request parameters are explained (type, required/optional, etc.).|
| Response Structures   |             | Response bodies are clearly defined with data types.               |
| Error Codes           |             | All possible error codes and messages are documented.              |
| Data Types            |             | Accurate representation of data types for parameters and responses.|
| Accuracy Verification |             | Documentation aligns with the actual API behavior.                 |

This section ensures that developers have all the necessary details to interact with the API effectively, referencing the [[api_spec]] for definitive structure.

## Usability and Navigation

The documentation should be easy to navigate and use as a reference.

*   **Searchability:** Can users easily search for specific endpoints or concepts?
*   **Table of Contents:** Is there a clear and functional table of contents?
*   **Linking:** Are internal links (e.g., to related concepts or definitions) implemented effectively?

## Examples and Code Snippets

Practical examples are crucial for understanding how to use the API.

*   **Code Snippets:** Are there clear, runnable code examples for common use cases in multiple languages?
*   **Input/Output Examples:** Are request and response examples provided for each endpoint?
*   **Best Practices:** Do examples demonstrate recommended usage patterns and adhere to standards defined in [[code_samples_guide]]?

This rubric helps maintain high standards for API documentation across projects.
