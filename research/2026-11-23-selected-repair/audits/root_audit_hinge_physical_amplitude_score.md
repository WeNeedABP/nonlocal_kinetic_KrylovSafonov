# Independent audit of the complete physical hinge amplitude bound

Date: 23 November 2026. Auditor: `/root`.
Candidate: `../notes/repair_hinge_full_physical_amplitude_score_bound.md`.
Exact Git blob: `bac7fefd83b3fa8a13a56a05e444b2670198c4dc`.
Identifier: **HPS37 audit**.
Outcome: **NO_GAP_FOUND in the stated physical-only estimate.**

I read the complete candidate and the complete HCC37 identity at
`cdac4e0e23ff24d79836323b9d8d1a80bf60df68`. I independently derived the
same bounded-receiver scalar estimate before reading the candidate.

At fixed old decision the raw receiving hinge can be arbitrarily
negative but is at most two, because all receiving heights are genuinely
nonnegative. Replacing it by its positive part only decreases the lower
linear term in the direction used in P4. Completing both positive squares
gives exactly `-2p^2(exp(B)cosh(A)-1)`. When A^2+B<=1 this is bounded
by C p^2(A^2+B); otherwise dropping the nonnegative incoming squares
and using the two upper receiver bounds gives -8p. Since p<=2, the
combined first-power majorant P3 follows. The sharper minimum in P5
also has the correct sign.

The physical completion P7 is exact: adding the full action to the
material derivative -2pYh/L adds back `2p K L_q h/L`. Since height
increments equal -L times raw hinge increments at this fixed decision,
the paired remainder has the stated `-2p delta^2 x` term. Active sources
have x=p. Inactive sources have derivative zero and leave only the true
nonnegative incoming hinge squares. Thus inactive births and remote
receivers are both retained.

No part of the positive delta_src J source allowance is used in the
scalar estimate. The exact Gaussian ratios give A=kappa w dot xi and
B=kappa^2|w|^2/2. The full stable radial integral of the displayed
minimum has the stated kappa^sigma(1+|xi|^2)^(sigma/2) scaling. Its
small and large mark integrability require precisely 0<sigma<2.
Constants are independent of cap height and classical derivatives.

The final negative weight is the FIRST hinge amplitude, not its square.
The candidate correctly retains its correlations with the Gaussian score
and inverse covariance after observer averaging. It also correctly records
the extra score-power cost when combining with an aligned receiver estimate.
Most importantly, its physical bound does not include the removed covariance
copy. The text explicitly leaves that obligation open and does not import a
pure decision reserve from the joint convex remainder.
