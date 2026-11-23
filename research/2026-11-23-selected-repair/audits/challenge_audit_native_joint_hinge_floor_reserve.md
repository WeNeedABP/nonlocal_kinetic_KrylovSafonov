# Independent audit of JBR37: native reserve in the full hinge floor

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_joint_hinge_native_floor_reserve.md`,
exact Git blob `ec0351f12f81ab7b01542e840f8b74ff867f8f7c`.
Verdict: **NO_GAP_FOUND in the stated old-pair clock payment by the
actual joint Bregman floor**. No full-current comparison is proved.

I read the full candidate and the complete HPE37, HCC37 and HAC37
sources, which were independently audited in this research window.
This audit checks the new use of the full threshold-crossing term,
including its true shifted decision and all receiving velocities.

For an active sender x_i=p_i>0, the exact scalar Bregman equals
(x_i',+-p_i)^2+2p_i(-x_i')_+. Since the receiving decision lies in
[-1,1], -x_i'>=h_i'/L-2. Thus J3 has the stated lower bound even
when the receiving hinge vanishes or crosses the cutoff. Dividing
by p_i is legal on the positive hinge pair. Summing and using
(a-2)_++(b-2)_+>=(a+b-4)_+ proves J6 from the native receiving
height bound, with its factor two and threshold 4L.

The two regression-aligned centers have deterministic difference
-lambda Delta x. A common translated Student draw therefore leaves
their receiving kinetic distance equal to d_lambda. Their shifted
output decisions generally differ, but only their actual bounds
were used in J3. There is no replacement by an old or independently
optimized receiving decision.

On the central score packet, each sender is at most one Student
width from its corresponding center. This gives the global density
domination C r^sigma |w|^(-d-sigma), including its entire tail.
It can be applied separately to each nonnegative Bregman integral
after averaging the common draw. The full hinge pair marginal is
K p_i mu; the factor p_i introduced by that marginal cancels the
division in J6. Restriction to E has only smaller marginals, which
is precisely the direction needed to bound by the full physical
floor. There is no inverse-amplitude constant left over.

This proves J9 and J10 with the stated L R^(sigma+chi)/(B0-4L)
coefficient. The right side is the actual HCC joint Bregman,
including the extra positive threshold-crossing term; replacing it
by the frozen-height decision energy would invalidate this proof.
No portion of the separate J source was used.

The annealed exceptional-packet bounds are exactly those checked
in the HAC37 audit. They use conditional Gaussian marginal bounds,
exponential positive covariance moments, and fixed inverse-block
moments, rather than independence or inverse exponential moments.
The choice of R and the restriction 4L<B0<=H give J12. The two
logarithmic exponents for chi=0 and chi=sigma are correctly kept
distinct.

The additional reserve is therefore real but has a specific input:
an OLD hinge-pair clock. No identity in this note transfers an actual
receiving-covariance pair or a changed decision to that clock. Nor
does it compare its absolute tail with every possible propagated
lower profile. Those gates are explicitly retained. No correction
to the frozen candidate is requested.
