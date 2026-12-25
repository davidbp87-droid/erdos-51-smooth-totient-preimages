# Erdős Problem #51 — exact least totient preimages of 2^X·3^Y, X≤240, Y≤160 (finite partial result)

## Problem
Is there an infinite set of totients a whose least preimages
ℓ(a)=min{n: φ(n)=a} satisfy ℓ(a)/a→∞? Open (erdosproblems.com/51);
no prize recorded in the sources checked. ℓ(a)/a=∏_{p|ℓ(a)}p/(p-1),
so the question is whether least preimages can carry ever more small
primes. For a=2^X3^Y every prime divisor p of a preimage has p-1
3-smooth (p=2,3 or a Pierpont prime 1+2^i3^j), and the barrier theorem
in the site's October 2026 report relates bounded ratios here to
Pierpont-prime infinitude.

## Prior state / novelty check (25 December 2026)
- Site report (21 Oct 2026): exact least preimages for 2^X3^Y with
  X≤120, 1≤Y≤80, none with ratio above 2+10^-20; largest known ratio
  overall then 2.044975.
- OEIS A393265 (record positions, b-file terms to 3.9·10^8 in the
  sources checked; a 24 Dec 2026 submission claims the next term
  575,651,577,856 with ratio 2.044822… — a different, non-smooth family).
- Zenodo/DataCite-style and erdosproblemaday searches on 25 Dec 2026
  found no 3-smooth census beyond the X≤120,Y≤80 rectangle.
  Dated search result, not a priority proof.

## Result (partial, finite)
Exact ℓ(2^X3^Y) for all 0≤X≤240, 0≤Y≤160 (table.txt; `none` = no
preimage), extending the prior rectangle by a factor 4 in area:
- 38,641 of 38,801 values have a preimage; the 160 exceptions are
  exactly X=0, Y≥1 (a=3^Y is never a totient value here).
- Ratio ℓ(a)/a: >2 for 91 values, =2 for 209, <2 for 38,341.
- Maximum ratio is 2+9.04·10^-21
  (=221360928884514619393/110680464442257309696), attained at
  (X,Y)=(98,1) with ℓ=p(66,1)·2^33, p(66,1)=1+3·2^66=221360928884514619393,
  and equally in the new region at (121,1), ℓ=p(66,1)·2^56.
  So even quadrupling the rectangle, no 3-smooth totient comes
  anywhere near ratio 3 (the {2,3} ceiling), consistent with the
  Pierpont primes being plentiful in this range.
This does not settle #51: ratios for non-smooth a already reach
2.044975…, and unboundedness remains open.

## Method
DP over the exponent lattice. Items are prime powers q=p^e with
φ(q)=2^dx3^dy: 2^e (e≥2), 3^e (e≥1), and Pierpont primes p=1+2^i3^j
(e=1; e≥2 would force p|φ(n), so p∈{2,3}). Items of one prime are
mutually exclusive (snapshot per group). Primality of each candidate
1+2^i3^j is proved by a Pocklington witness (p-1 fully factored);
compositeness by a Fermat witness; all witnesses are in primes.json
(791 primes, 38,008 composites). Long-double log costs rank
candidates; any candidate within 10^-12 in log-cost of the incumbent
(5,842,021 cases — genuine near-ties from large Pierpont primes) is
compared exactly with a 768-bit integer. Float error is <2·10^-14
(≤400 items, ulp at 340 is 2^-55), so no better candidate is lost.
Runs at nice -n 10 in seconds.

## Verification
- `verify.py`: factors every ℓ in table.txt from the definition,
  checks φ(ℓ)=2^X3^Y and recomputes all statistics.
- `alt_verify.py`: checks all 38,799 primality/compositeness
  witnesses; independent exact-integer Python DP for X≤70,Y≤45
  agrees with the table; brute-force least preimages for a≤2000
  agree; negative control (mutated entry) rejected.
- `run.sh` regenerates everything and runs both verifiers; also run
  from a clean copy before publication.
