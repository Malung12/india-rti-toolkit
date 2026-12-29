# Contributing to India RTI Toolkit

Thank you for helping make Right to Information filing clearer and easier for Indian citizens!

## Ways to Contribute
- Add **state-specific RTI templates** (e.g., Maharashtra, Karnataka, Tamil Nadu, Uttar Pradesh, Delhi, Kerala, West Bengal, etc.) with accurate citations to respective State RTI Rules.
- Add **regional language translations** (Hindi, Marathi, Tamil, Telugu, Kannada, Malayalam, Bengali, Gujarati, etc.).
- Add **topic-specific templates** for real-world public interest use cases.
- Improve existing wording to stay tightly aligned with **Sections 2(f), 2(j), 6, 7, 8, 18, and 19** of the RTI Act, 2005.
- Fix typos, broken links, or outdated procedural notes.

## Template Guidelines
1. Use clear uppercase bracketed placeholders: `[APPLICANT_NAME]`, `[PIO_ADDRESS]`, `[DATE]`, etc.
2. Keep application bodies concise and under **500 words** where applicable (Central RTI Rules, 2012).
3. Frame questions strictly to seek **existing information/records**, never grievances or opinions.
4. Cite exact sections of the RTI Act, 2005 accurately.
5. Never include real personal data (phone numbers, addresses, Aadhaar numbers, bank details) in examples or templates.
6. Add a short note if a template applies only to Central Government or a specific State.

## Pull Request Process
1. Fork the repository and create a branch (`git checkout -b feat/add-karnataka-template`).
2. Make your changes and verify formatting.
3. Run `python scripts/draft_rti.py --list` to confirm new templates are discovered properly.
4. Open a Pull Request describing what you added and which authority/rules it references.
