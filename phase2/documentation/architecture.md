# Architecture

The browser loads `frontend/index.html`, CSS and JavaScript from FastAPI's `/static` mount. JavaScript calls only local `/api/...` routes. `app.py` creates one KnowledgeBase and DialogueManager. `dialogue_manager.py` combines intent recognition, curated topic content and state. Logical reasoning routes call the inference modules against the same knowledge base.

The knowledge base is seeded in Python for transparency and can be extended with `add_fact` and `add_rule`. Facts are ground predicate terms; rules are universally quantified Horn clauses represented as premise tuples plus one conclusion. This implementation keeps state in process memory; restarting the server resets user-added facts and conversation context.
