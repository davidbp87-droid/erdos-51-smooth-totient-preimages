# Adversarial self-audit (depth 2/2, no independent reviewer)
- Finite census only; #51 remains open, no prize claimed. The max
  ratio 2+9e-21 must not be read as evidence about general a (known
  ratios reach 2.044975 for non-smooth a).
- Exactness rests on: item completeness (p|n, φ(n)=2^X3^Y ⇒ p-1
  3-smooth; exponent e≥2 ⇒ p∈{2,3}), group exclusivity snapshot,
  Pocklington/Fermat witnesses (all rechecked in alt_verify.py), and
  exact comparison of every candidate within 1e-12 log-cost (float
  error <2e-14). An earlier DP version without group exclusivity was
  caught by the φ check and discarded.
- Novelty search-based only (25 Dec 2026); table is unconditional.
- Clean-copy run of run.sh performed before publication.
