# Independent written audit of the spatial ballistic observation

Date: 2026-11-14 UTC. Reviewer: /root.

Reviewed SBO v1, `notes/spatial_ballistic_observation_retains_source_and_fine_closure.md`, exact Git blob `788fb00422363ef647e102acf5cb263df3f57cf8`, as written by /root/covariance_gate. This review reconstructs its main identities against JBP v1 and the PRC current. It is a written mathematical review, not formal verification.

## Exact observations checked

The new experiment is the literal marginal in F of the old weighted joint experiment: integration of rho(v-D) in D gives one. Its posterior must be recomputed. In particular its Bayes risk increases under this marginalization, but that inequality supplies neither a current estimate nor the required fine upper bound. SBO keeps those distinctions.

At fixed epsilon, the kernel g(v) phi_epsilon(f-x-(T-t)v) has zero kinetic transport derivative. Its first and second physical-velocity derivatives are output-L1 bounded independently of the hidden parent, using bounded derivatives of g and Gaussian derivative norms. Paired even marks are therefore integrable near zero; the full outer mark measure is finite. This gives the L1 density evolution before differentiating the homogeneous Bayes integrand. The latter's gradient is bounded by one. The fixed-floor posterior score passage is the same conditional Gaussian-moment argument as PRC-L, and no derivative of the rough physical row occurs.

For completeness, at a finite mark cutoff the small current expands into

    2 E[(I-u) q (G'/G) Delta u]
        - E[q(G'/G)(Delta u)^2]
        - E[(I-u)^2 (L_q G)/G].

The part with G'/G replaced by one equals, after even pairing and conditioning on F,

    int p(f) Cov(I,q(w)|F=f) delta^2_(tau w) u(f) df nu(dw).

The remaining small cross term is bounded by half the physical square plus C R, since the ground ratio differs from one by C|w|. The small ground potential costs C R after pairing. The large part must instead remain

    - E int_(|w|>1) q(G'/G)|I-u(F+tau w)|^2 nu(dw)
       + E (I-u)^2 int_(|w|>1)q nu(dw).

Its second term costs C R and its first is the complete receiving loss. This independently recovers SBO11--13 with the claimed signs and constants. There is no bound here for the spatial covariance itself.

## Source, fine budget, and parameter order

The source remains the genuine same-time product birth. At each source point the F density follows from the explicit change of variable v=(f-x-epsilon Z)/tau. Restricting |Z|<=1 on the retained compact source/output sets gives a strictly positive structural lower bound, uniformly in 0<epsilon<=1. Equivalently every F-only predictor is a permitted joint predictor in JBP15. The actual two-color source-mass premise is inherited unchanged from JBP; SBO does not claim a new source-mass theorem.

JBP17 is obtained using a classifier depending only on F and the known physical time. Its actual loss is unchanged by integrating D. Consequently the exact same proof bounds SBO's new posterior risk. This is the correct direction of the fine argument; marginalization alone would give the opposite inequality.

Finally integrate the exact reverse-time identity with exp[-(C0+C1)tau]. The zero population face at tau=T-a and the predictor-uniform source floor give a positive fine lower bound if SBO14 holds. Integrating over logarithmic fine scales contradicts the constant fine upper budget in the original fixed-floor/native order. C_epsilon errors are harmless only when they multiply errors sent to zero at the fixed floor, and not as the structural risk clock.

## Conclusion and scope

No gap found in this auxiliary reduction at the cited scopes. It removes the entire auxiliary velocity output and produces a simpler, genuinely spatial signed-prefix obligation. It supplies no sign or estimate for that obligation, and does not prove the target theorem. The separate TSP estimate is stronger when retaining the old joint posterior is necessary; neither posterior may be substituted into the other's formulas without rederiving the experiment.
