# Independent audit of the reset-width optimized source margin

Date: 19 November 2026 UTC. Auditor: `/root/native_law`.

Candidate: `../notes/receiving_two_reset_width_optimized_source_margin.md`,
RWO32 version 1, exact Git blob
`2690a16b0a29e95b0edc4a8928441a64d3ffb101`.

Verdict: **NO_GAP_FOUND** in the stated auxiliary and necessary-source-
margin scope. The entire candidate and its complete PRF32 input
`2fe7af6a15423793a9d6baa98e517cdb3e1b04d3` were read. The auditor
also read the complete NDF/WFM/SHF sources at their versions cited
in PRF and RWO. This review reconstructs all changes caused by the
large second receiving width, including the full physical receiving
cost; it does not infer the missing native source upper estimate.

## 1. The broadened reset remains a channel of the actual row

For `B=T^-a`, `0<=a<=1`, and `h in [T/2,T]`, the first construction
has `L=C0/(eta h)`. Hence B/L is uniformly bounded. Since rho_B has
height `B^-d ||rho0||_infinity`, the proposed envelope density is

    2 a2 (R+B)^(-d-sigma) ||rho0||_infinity

on its ball of radius R+B. This is dominated by a fixed small
fraction of the stable lower density at every nonzero mark if a2
is sufficiently small. It is finite, even and state independent.
The residual small-mark core, positive finite proposal restoration,
and uniqueness of the original finite-interlacing law therefore work
exactly as in PRF. The actual law is preserved.

The second proposal clock has rate 2k2, with a fair sign; the retained
positive reset has rate k2. Its full cost is
`k2=a2 B^d (R+B)^(-d-sigma)`, comparable to
`B^d L^(-d-sigma)` because B<=C L. The two schedule factors are thus
`delta L^-sigma` and `delta B^d L^(-d-sigma)`. Their product has
power `T^(d+2sigma+2-ad)`. Their exponential no-other-proposal
factors stay bounded below, since both clock probabilities are small
uniformly at small T. No factor B^d is obtained for free from a
receiving density whose supremum was left fixed.

## 2. Large free flight is retained in one common reference

The first-mark extraction still gives Abar the same probability
density r independently of s2 and u. The pre-reset error and gate
failure bounds do not involve the new receiving u. The full residual
row remains even and uniformly elliptic, so its centered velocity
maximal estimate and its NDF translation modulus are uniform also
when its starting velocity u is large.

After the reset, write the actual displacement as
`D_i=u(h-s2)+N_i`. Integrating the centered maximal estimate gives
`E|N_i|^beta<=C h^(beta(1+1/sigma))`, uniformly in u and the row.
Conditional on s2,u the position-independent future is independent
of Abar, exactly as required for convolution against r. The smooth
translation estimate for r then proves RWO5. The deterministic
term u(h-s2) is never charged as a small error.

The reference distribution in RWO4 is identical for the two rows:
the scheduled s2 law and reset density rho_B are the same, while
the first-mark extraction made Abar independent of both. It is a
mixture of translates of one r, so it retains a uniform derivative
bound; its support remains in a fixed compact because hB<=1 up to
the harmless fixed chart constants. The original PRF16 step removes
the pre-reset error conditionally with the actual future smoothing
kernel. It needs no regularity of q in the velocity state and does
not couple futures under two different rows.

## 3. The cutoffs are relative to the actual rare cohorts

With |u|<=B, the upper-row maximum bound gives
`P(|Y_h|>3B)<=C h B^-sigma` on each reset cohort. The position
reference has fixed compact support, and the two centered errors
have the stated beta moments. Enlarging the fixed position ball
therefore gives RWO6. These are conditional relative losses after
the state-independent schedule and mark selection. They are not
whole-population probabilities divided by the small schedule mass.

Choosing eta first and T small leaves a fixed fraction of each
cohort within a fixed original-position ball and `|V_h|<=C B`.
The affine forecast chart has fixed bounds, so no additional
T-dependent Jacobian loss is introduced into common mass. Integrating
over original observation times in [T/2,T] adds one T, giving
`m_B(T)>=c T^(d+2sigma+3-ad)`. NDF's spatial density with a terminal
velocity measure supplies measurable restricted densities; their
pointwise minimum is a genuine time-retaining common submeasure.

## 4. The original receiving and source constants are fully paid

For a live sender with |v|<=C B and a receiver in the fixed multiple
of B, the stable density is at least `c B^(-d-sigma)`. The two bad
receiver sets have summed volume at least `c B^d`, because the
original bounded hinges are complementary and the first-height
threshold is strictly positive. Integrating the same actual first-
bad-jump compensators therefore bounds common alive occupation by
`C B^sigma p_h(T)`, with the stated power. The true height-exit
jump and simultaneous source-box exits remain in that compensation.

Removing dead paths from conservative occupation costs at most
`T[p_h(T)+p_B(T)]`. Thus RWO10 follows with no omitted velocity-tail
term. The exact stopped source inequality then gives

    D+e_reg+beta_j+s_j T+C T^(1+a sigma) p_B
         >=c T^(d+2sigma+3-a(d-sigma)).

Indeed `C B^sigma+T` is comparable to B^sigma for B>=1 and small
T; its reciprocal contributes B^-sigma=T^(a sigma), including to
the source-box coefficient. This verifies RWO11's signs and powers.
For each fixed T the receiving ball, though possibly large, is
finite and can lie inside the growing original source box before
the j-first limit. Its size is not chosen after that limit.

The exponent is affine in a. Its minimum on [0,1] is attained at
a=1 if d>sigma and a=0 if d<=sigma, giving exactly
`P_opt=3+2sigma+min(d,sigma)`. At d=sigma all choices have the same
power. The result is a sufficient communication/source scale,
not an asserted optimal asymptotic.

An actual same-history source upper bound smaller than this scale,
with the prescribed fixed-T j-first then alpha order, would close
the stated conditional gate. RWO supplies no such bound. In
particular neither continuity at birth nor an O(T) source estimate
meets the required comparison automatically. The unrestricted target
remains open.
