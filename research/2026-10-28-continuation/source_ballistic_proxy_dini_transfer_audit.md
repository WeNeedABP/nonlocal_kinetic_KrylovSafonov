# Independent audit of the ballistic-proxy Dini transfer

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in BPD at Git blob
`f50bcf58781924746cad4e53b6a7928fc091abd6`.

Source `source_ballistic_proxy_dini_transfer.md` and its full LDB input
`rank_log_transport_dini_label_blur.md`, blob
`77bbb229a15e1a8fba87e97ccff2d449c7209c28`, were read in full.
The SCL-to-LDB implication is an explicit assumed established input.

1. The velocity maximal tail bound uses only the original compensator.
   Split at a fixed fraction of u. The large-jump occurrence probability
   and conditional Doob bound for the compensated small-jump martingale
   are both O(h u^(-sigma)). Increment symmetry removes every truncation
   drift. No first velocity moment, independent increments, or conditional
   law after a future restriction is invoked. Multiplying the maximal
   increment by h gives exactly h^(sigma+1) r^(-sigma) for the ballistic
   position error.

2. The common proxy submeasure is well-defined for arbitrary finite
   Borel measures, including spatially singular ones. Conditional
   record kernels can be taken on the canonical standard Borel path
   space. Lifting their common output measure gives dominated record
   marginals and preserves BOTH the base time and physical endpoint
   time. The product of the two conditional kernels introduces no
   unauthorized change to an actual compensator: only a coupling of
   the already existing finite record measures is constructed.

3. Discarding either bad record costs at most the sum of its dominated
   original error masses, hence the stated O(|J| h^(sigma+1) r^(-sigma)).
   Arbitrary future-dependent weights bounded by one are harmless for
   this unconditional bound. Every retained actual pair has distance
   at most r. The ENDPOINT velocity restriction is precisely what
   gives w_B times either retained marginal bounded by nu_i; a bound
   only on the initial velocity would not suffice and is not used.

4. The chosen density is uniform on an interval of length 4r. Centers
   separated by at most r have common interval length at least 3r,
   giving overlap at least 3/4. For nonnegative functions, the minimum
   of their two integrals dominates the integral of their pointwise
   minimum. Applied at each physical time to the retained coupling and
   then integrated, this yields b(r)>=3 w_B mass(kappa)/4. All factors
   and inequality directions are correct.

5. Substitution r=h^gamma gives positive error exponent exactly for
   0<gamma<1+1/sigma. The change of variable in dh/h is gamma^(-1)
   dr/r, proving Dini integrability from the actual LDB budget. The
   optional direct logarithmic bound also follows by applying SCL to
   w_B kappa. It is weaker than the integrated Dini conclusion and
   does not itself prove that conclusion.

6. The stated limitations are substantive and correct. A positive
   power lower bound for proxy overlap is compatible with Dini
   integrability; no exact proxy segregation follows. The common
   physical base time cannot be replaced by two independently averaged
   base times. Energy of a time-averaged phase measure does not control
   fixed-time phase energies on the equal-time diagonal.

The result is a quantitative transfer for the given same-time actual
law and measurable weights. It supplies neither the missing nonintegrable
lower accumulation nor the fixed-time phase disintegration required to
apply the free-path criteria. No target resolution is implied.
