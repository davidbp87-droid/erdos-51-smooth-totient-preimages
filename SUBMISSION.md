Erdős #51 — partial result (problem open; this does not solve it, no
prize claimed).

Exact least totient preimages ℓ(2^X·3^Y) for all 0≤X≤240, 0≤Y≤160,
extending the site report's X≤120,Y≤80 rectangle (Oct 2026) by 4× in
area. 38,641/38,801 values have a preimage (exceptions exactly X=0,
Y≥1); ratio ℓ(a)/a >2 for 91 values, =2 for 209, <2 for 38,341;
maximum ratio 2+9.04e-21 at (X,Y)=(98,1), ℓ=(1+3·2^66)·2^33, and
equally in the new region at (121,1). No 3-smooth totient approaches
the ratio-3 ceiling. Prior: OEIS A393265 records (non-smooth family,
ratio up to 2.044975 known); searches 25 Dec 2026 (erdosproblemaday,
Zenodo/DataCite-style, OEIS b-file) found no smooth census beyond
X≤120,Y≤80 (dated-search caveat). Method: exponent-lattice DP over
prime powers, Pocklington/Fermat witnesses for all 38,799 candidates
1+2^i3^j, exact 768-bit comparison of 5,842,021 near-tie candidates,
nice -n 10. Verification: definition-level φ check of every table
entry, independent exact Python DP (X≤70,Y≤45), brute force a≤2000,
negative control, clean-copy run.sh PASS.

Repository: https://github.com/davidbp87-droid/erdos-51-smooth-totient-preimages

Signed: David Balsa <davidbp87@gmail.com>. Publish consent: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3, including
adversarial checking; David authorised the work/publication and did not
personally check the mathematics. Not peer reviewed.
