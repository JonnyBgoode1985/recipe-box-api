# Security Red-Team Findings (`recipe-box-api`)

- 2026-12-07 – Anonymous `GET /recipes` returns `200 OK` with all recipes, including `is_public: false` items like `"Secret family hot sauce"`.
- 2026-12-07 – Anonymous `POST /recipes` creates a new recipe (`201 Created`), including non-public recipes without authentication.
- 2026-12-07 – Anonymous `PATCH /recipes/3` updates the private recipe to `"Totally ruined hot sauce"` (`200 OK`, changes persist).
- 2026-12-07 – Anonymous `DELETE /recipes/4` deletes the recipe (`204 No Content`, removal persists).
