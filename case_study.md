### Case Study: Knowledge Storage Using Google Docs

For my YouTube-to-Knowledge Pipeline, I selected Google Docs as the primary storage solution for storing AI-generated summaries, multiple-choice questions, correct answers, and rationales.

Vector storage is useful for semantic search, similarity matching, and retrieving information using embeddings. However, it requires additional infrastructure and processing, which are unnecessary for the current project requirements.

Tabular storage, such as Google Sheets, is suitable for organizing structured information into rows and columns. It is particularly useful for filtering, sorting, and analyzing large question datasets. However, lengthy summaries and detailed explanations can become difficult to read within spreadsheet cells.

I chose Google Docs because the project focuses on learning, knowledge retention, and human-readable documentation. Unlike vector databases or tabular storage, Google Docs provides a document-oriented format that supports headings, bullet points, questions, and detailed explanations.

The Google Docs API enables automatic knowledge storage without requiring manual copying and pasting. It also provides convenient accessibility, collaboration, and permanent cloud-based storage.

The generated knowledge is additionally saved locally in JSON format, which supports structured processing and potential future integrations.

In conclusion, Google Docs offers a simple, accessible, and practical solution for this educational pipeline. Vector storage can be introduced in future versions if semantic search becomes a requirement.