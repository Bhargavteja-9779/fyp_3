# Decisions

## 2026-12-01T16:25:43Z D-001 Project identity
Repo name is fyp_3, not amr_3; N=3 is read from the trailing number. Project ID amr_3.
Sibling repos are named fyp_<k> under the same owner, so E.2b checks fyp_1..fyp_13.

## 2026-12-01T16:25:43Z D-002 Network environment
Alternatives: (a) stay on Default (no literature/data hosts reachable; project impossible),
(b) switch to sibling env fyp_1/fyp_2, (c) create own env. Chose (c) so this repo's hosts are
independent of siblings' environments.
