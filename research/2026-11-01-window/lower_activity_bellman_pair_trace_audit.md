# Independent audit of the subquadratic kinetic Bellman trace

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_bellman_subquadratic_pair_trace.md`, blob
`5f9cf0c8459762b0bb05c8377a8e8c12f1be96cd`, complete BPT1--6.
Verdict: NO_GAP_FOUND. This is a genuine actual-row improvement of
the trace exponent, with the source-comparison limitation stated there.

## BTA1. Uniform curvature in both stable-order regimes

Write k=1+sigma and normalize S(y)=1. The parameter set
(y^2+a^2)^(k/2)+c^k=1 is compact. For sigma>1 and q=1 the profile is
convex, and its second difference on 2<=|w|<=3 is strictly positive
uniformly on this compact set. At a=c=0 it is |y| with |y|=1, whose
increment crosses the corner and is still positive. Local second
derivatives are uniform for |w|<=1/4; the linear large-w bound is
integrable precisely because sigma>1. Uniform weighted continuity as
q increases to one therefore controls BOTH positive and negative
parts and proves the stated Pucci lower bound for q<1 close enough.
Choosing q>sigma-1 at the same time is possible.

For sigma<=1 the local normalized profiles have a uniform
C^(1,k-1) bound when k<2, or a C2 bound when k=2. This gives a
second-difference bound C|w|^k; k>sigma makes its stable integral
finite. The negative part outside a fixed neighborhood is at most a
constant, uniformly for q in [sigma/2,sigma). At large w the positive
second difference is at least c|w|^q with uniform c after a fixed
large threshold. Its integral grows as 1/(sigma-q). The lower
ellipticity contribution therefore dominates the bounded negative
upper-ellipticity contribution for one structural q<sigma. This
reconstructs the all-order extension without assuming a sign formula
for a fractional Laplacian power.

## BTA2. Odd profile, regularization, and actual coefficients

For the odd normalized profile y S(y)^(q-1), the only potentially
singular second derivative contains y times the second derivative
of (y^2+a^2)^(k/2). It is bounded because k>1. Thus its local C2
bound is uniform even as a tends to zero with c>0; the tail has
growth |w|^q and is integrable since q<sigma. The transport powers
in BPT7 are correct: multiplying a D derivative by Y gives exactly
S^(q-sigma). Choosing b small and then M large proves BPT8.

The D jump of the odd part is
2Y(Y^2+a^2)^((q-1)/2), so its transport atom is the positive measure
2 delta(D)Y^2(Y^2+a^2)^((q-1)/2). The even part is continuous in D
and creates no such atom. Convolving the WHOLE test only in D is
legal: the Bellman inequality holds for every admissible row, hence
one holds the actual current row fixed during that test convolution.
No translated row or phase-only Markov property is introduced.

Both profiles are uniformly q-Holder in Y. For the odd one its
derivative lies between q S^(q-1) and S^(q-1); integrating this bound
and using S>=|Y| proves the claim across zero as well. Therefore the
missing lower-floor tail costs only C r_*^(q-sigma), independently of
D and a. This verifies the bounded-jump/local-floor scope.

## BTA3. Ito, one-sided visits, and the time trace

At a>0 the D-convolved test is smooth enough for the jump Ito formula.
Its growth is bounded by 1+|Y|^q+|D|^(q/k). Choose q<q'<sigma.
The conditional stable-upper maximal tail estimate gives uniform
q' moments of the future velocity increment and hence uniform
integrability at localization stopping times. For sigma<=1 this
argument does not require the raw velocity to be an integrable
martingale. Fatou and endpoint uniform integrability give BPT12.

Since q<1, decreasing a increases the nonnegative tube integrand
to |Y|^(q+1), so monotone convergence is available. The mollifier
is supported in (0,delta): an outgoing right-moving segment from a
level visit captures its FULL unit mass and contributes Y_t^q.
This includes an initial-time visit and avoids an unsupported
two-sided crossing assertion. Finite disjoint segments followed by
Fatou and countable exhaustion give BPT3; tangent visits have zero
weight and require no assertion.

The subsequent first-hit argument uses the actual conditional
potential after a stopping time with bounded velocities. Stable-upper
increment control and the inherited buffered spatial PTC bound give
the same h^beta first-hit probability as CPT. Coarea then gives the
tube exponent p_0=1+q, and bounded-patch domination gives every
p>=p_0. Thus the strict improvements p_0<2 and, for sigma<=1,
p_0<1+sigma are supported.

Finally BPT6 follows directly from
|V-V'|^2<=omega(delta)^(2-p_0)|V-V'|^p_0 when BOTH current particles
belong to the same compact graph piece. The source correctly retains
that restriction before the tube limit. Neither mixed graph/complement
traces nor arbitrary-source absolute continuity follow from it.

## Addendum: the strict-slack occupation potential

Extended source: blob `28148ced4a1c2442c0434694431d5f1527fc4dad`,
including BPT7. The added corollary is valid. Increasing M strictly
beyond the amount needed to dominate the odd term retains a positive
multiple of S_a^(q-sigma) in the same generator inequality. Its
D convolution is nonnegative and passes through the actual Ito
estimate with the same endpoint bound. As a and the D-mollifier width
decrease to zero, Fatou gives BPT14. At the joint origin the mollified
negative power tends to infinity, so the convention there is correct.
The lower-floor version adds only the already paid horizon constant.
This is a joint pair potential estimate, not source absolute continuity.
