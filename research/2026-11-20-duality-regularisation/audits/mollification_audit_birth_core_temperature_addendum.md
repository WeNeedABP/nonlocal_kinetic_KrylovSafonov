# Supplemental audit of the BHK34 core-temperature choice

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: current BHK34 exact
**12a99e9e49592da80ef95efef7a9c12ddb7b2327**.
Earlier complete audit: **f3858efb8b60a2dbd130cb355ecff94b52fe1f8d**,
of exact **c5d23242e18393b6e62fc5cea0ace44c053789eb**.
Verdict: **NO_GAP_FOUND in the added parameter choice.**

I checked the change of the initial threshold convention to
M0>=max(1,c0) and read the entire new Section B6. The earlier source,
stopping, construction and current-gate arguments are unchanged.

At theta=1/M0, fixed M0 and alpha tending to zero,

    [1-G(M0)]/p -> log 2,
    source debit in B7 <=C p A T_*/M0.

The single joint deficit/birth budget therefore gives the stated
O(A T_*/M0) sink bound. The temperature must be fixed jointly with
the threshold before constructing the law; the candidate does so.
The conditions alpha^p=o(p), p/alpha tending to infinity and the
j-first error passage remain sufficient at this fixed temperature.

An allowance d_B still costs C d_B/p at the sink. It does not gain
an artificial factor 1/M0. The source derivative on the own core is
comparable to p/M0, so p tau_B/M0 is indeed the explicitly normalized
multiplier scale. Since M0 is fixed, this is also consistent with the
structural-constant formulation in CSM34 using p tau_B.

The addendum improves the threshold dependence without proving
feasibility of the unconstrained Young row or altering the remaining
constrained-current obligation.
