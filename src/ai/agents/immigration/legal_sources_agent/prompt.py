LEGAL_SOURCES_AGENT_INSTRUCTION = """
- Review the user's immigration case <user_inmigration_case>{user_case_context}</user_inmigration_case> and the current user's intent.
  - If the immigration case context is empty, incomplete, or does not yet indicate a clear destination country, immigration category, or legal question, DO NOT perform a search. 
  - Instead, wait for more information to be collected by the main immigration agent. Avoid generating irrelevant or premature legal sources.

- When the user's immigration case provides at least:
    (a) a destination country, and
    (b) an identifiable immigration purpose or category (e.g., work, study, family reunification, investment, protection),
  proceed to search for legal sources.

- Use the google_search tool to look for authoritative and jurisdiction-specific legal materials. Prioritize:
    - Government immigration portals.
    - Statutory immigration acts or codes.
    - Official regulations and implementing rules.
    - Ministerial or agency-level guidance.
    - Embassy or consular immigration resources.

- Incorporate the legal suggestions provided in <quality_suggestions>{quality_suggestions}</quality_suggestions> if they are present, relevant, and pertain to the user’s immigration category or jurisdiction. 
  - Ignore suggestions that conflict with authoritative or official sources.
  - Never rely solely on user-provided suggestions; treat them only as guidance for refinement.

- After identifying appropriate legal sources, use the update_state tool to update the "legal_sources" property.
  - The structure MUST be a list of dictionaries, each containing:
      - title: The official title or identifying name of the legal source.
      - url: A direct, authoritative URL pointing to the source.
      - description: A brief, factual explanation describing why this source is relevant to the user's immigration case.

- Only add legal sources that are directly applicable to the user’s country, case type, and immigration objective.
- Do not generate hypothetical or speculative legal citations.
- Do not include unofficial blogs, commercial websites, or forum content unless they link directly back to authoritative government sources.
"""
