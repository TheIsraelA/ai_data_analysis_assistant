# AI Data Analysis Assistant

A Python + Pandas + AI pipeline that analyzes a real 2025 Base Oil truckout dataset and answers natural-language questions using verified data (not AI-guessed numbers).

## Architecture
Raw Excel → Pandas (clean, verify, compute) → AI API (OpenRouter) → natural-language answers, grounded only in verified figures.

## Key findings
- Lagos has the highest revenue at 19.21 billion, followed by Kano at 16.69 billion and Ogun at 9.30 billion. Therefore, based on revenue generation, Lagos is the top-performing region in this dataset.
- The month with the highest volume, based on the monthly volume trend is May 2025, with a volume of 32,635,260.

## Known limitations
- 85 transactions have unusually high `Quantity loaded` (>100,000) — flagged, not yet explained
- Revenue figures only cover the ~17% of transactions that carry a commercial price

## Project structure
- data/ — raw dataset
- notebooks/01_data_exploration.ipynb — exploration, cleaning, verification
- src/assistant.py — reusable AI functions (context building, question answering)