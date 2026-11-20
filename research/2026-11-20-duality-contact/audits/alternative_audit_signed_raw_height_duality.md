# Independent scoped audit: signed raw-height duality and logarithmic tails

20 November 2026. Reviewer: `/root/duality_alternative`.

```text
CANDIDATE_VERSION:
  SRD35 bb6255911310755104b0321499c154c5bac368fb
  envelope_signed_raw_height_duality_log_tail_price.md
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-worker reconstruction of the complete frozen candidate. The
  exact LPB, NCI and MAP29 sources preserved under provenance/envelope_sources
  were also read for the global lower tail, classical diagonal, source
  sign, own-anchor martingale and witness interface.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked the signed original field, legal continuous minorant, global radial
  convex lower bound, scaled-normal contact radius and raw-height bounds,
  exact dual drift and receiver identity, full negative-curvature integral,
  transported-normal budget and retained common time level. The review does
  not establish long-time constants, contact-image overlap, or the target.
VERDICT:
  NO_GAP_FOUND in the stated fixed-strip auxiliary estimate. The source-free
  raw equation is obtained by keeping the actual signed raw field; it is not
  obtained by discarding the source of an added positivity barrier.
```

## 1. Native hypotheses and the witness

LPB explicitly supplies the original raw lower log-power bound after an
alpha-first classical diagonal whose exterior radius can be exponential in
1/alpha. NCI preserves all original receiving velocities and gives the
actual source tending to zero divided by the fixed alpha. On a fixed strip,
equivalence of the LPB gauge and the declared positive quadratic gauge costs
fixed geometry constants; L_gamma(Cr)=C^gamma L_gamma(r)+L_gamma(C) preserves
uniformity as gamma decreases. The candidate correctly does not assert
those geometry constants are uniform under a later change of horizon.

MAP29 supplies an original own-anchor martingale U(t,Z_t^i). Thus the signed
own raw deficit has expectation zero. Its negative part is integrable by
S2 and a beta moment with beta>gamma0. The positive part has the same
expectation. A fixed large phase ball and a fixed high positive threshold
each exclude at most one quarter of the probability, leaving a bounded
height witness. Uniform approximation on this fixed witness compact, with
error divided by alpha small, transfers the witness to classical stages.
This argument only uses the original own law and its original tail moment.

The stated refinement with growing witness radius is also correct: on the
inside event the signed expectation is at most the negative tail expectation.
If that is <=1 and the inside probability >=1/2, some inside point has raw
value <=2 (up to an arbitrarily small strictness allowance, removable by a
harmless increase of the threshold). Its quadratic cost remains to be paid.

## 2. Global minorant and envelope receiving tail

The cutoff construction uses a LOWER obstacle Rhat<=R, appropriate for the
convex minorant. It preserves the same log-power lower bound and agrees
with the original field near every legal maximizer and witness. Its source
equation is never substituted for the original equation at a receiver.

For the radial scalar f_c in section 4,

    f_c'(s)=s[c-K(1+s^2)^((gamma-2)/2)].

This is nonpositive up to s_* and nonnegative afterwards. On s>=s_* the
candidate's formula for f_c'' is nonnegative. Flooring f_c at its minimum
on [0,s_*] therefore gives a convex NONDECREASING radial profile, whose
composition with |Qbar^(1/2)z| is a convex function. It lies below the lower
obstacle and hence below g. Inside the floor, subtracting c|y|^2/2 leaves
an additional nonnegative term c(s_*^2-|y|^2)/2. Outside the floor there is
equality with the original radial expression. This proves precisely S8.

In particular the envelope lower tail is log-power, not a negative
quadratic. That distinction is essential for stable integrability when
sigma<2. The positive envelope tail is bounded by the original positive
tail because Kenv<=Rhat<=R. Both full receiving tails are therefore paid.

## 3. Scaled normals and contact size

The witness gives a lower bound on Phi(t,cP) uniform for bounded P and
c<=1. At any maximizer this and the raw lower tail imply S11. Under
gamma[1+log(1/c)]<=theta, the trial radius
rho=C sqrt([1+log(1/c)]/c) satisfies rho^gamma<=C_theta and
L_gamma(rho)<=C_theta[1+log(1/c)]. Its quadratic term dominates the lower
tail after the fixed multiplicative C is enlarged.

For r beyond that trial radius the derivative of the difference in S11 is
c r-c a-K r^(gamma-1). The stated conditions r>=2a and
c r^(2-gamma)>=2K make it nonnegative. This verifies the exclusion of all
larger radii, including the claimed uniformity in gamma. The same elementary
calculation bounds r_* by a constant times rho_c.

Completing the square in cP.z-cqbar gives S13: the RAW contact height is
bounded ABOVE independently of c, even though its negative part can grow
like log(1/c). This is exactly the sign needed later. Convex duality gives
grad_P Phihat=c z and thus the O(sqrt(c log(1/c))) normal oscillation.
The potential itself may still have an O(log(1/c)) common level.

## 4. Exact original source identity and the full negative-curvature price

The compact maximizer is unique at normal differentiability points. The
source contact is in the region where Rhat=R. Frozen-maximizer time
differentiation, the first-order contact condition and Yqbar=0 give

    (partial_t-p_x.grad_(p_v))Phi=-YR.

Scaling p=cP preserves the same kinetic dual drift. At a contact, the
supporting affine function gives delta^2 Kenv>=-c w^TQbar_vv w. The original
gap W=R-Kenv is nonnegative and vanishes there, with local O(|w|^2) behavior.
Consequently L_k R=P_K-N_K+D, with exactly the displayed factor conventions
and the full original receiving values. This proves S22 with source -s.

Inside |w|<=rho_c, the negative curvature costs
C c rho_c^(2-sigma). Outside that radius, both receivers and r_* are bounded
by C|w| in the quadratic gauge. S8 and the contact UPPER height bound imply
the cap C[1+L_gamma(C|w|)]. Direct integration gives

    int_rho^infinity L_gamma(Cr)r^(-1-sigma)dr
      =rho^(-sigma)[L_gamma(Crho)/sigma
                    +(Crho)^gamma/(sigma(sigma-gamma))].

The two 1/gamma contributions cancel in this exact expression; introducing
a separate 1/gamma tail estimate would lose the result. Since gamma is
uniformly below sigma and gamma log rho_c is bounded, the outer cost is
C rho_c^(-sigma)[1+log(1/c)]. Both pieces equal, up to fixed constants,

    c^(sigma/2)[1+log(1/c)]^(1-sigma/2).

All physical marks are present. No coefficient regularity or receiver-row
symmetry is used. The original raw negative/positive curvature comparisons
in S25 follow from adding the nonnegative two receiver gaps.

## 5. Common time level, boundaries, and remaining scope

The transported test rho_t(P)=rho_0(P_x,P_v+tP_x) solves Ydual rho_t=0.
Differentiating its pairing with Phihat gives the integral of Ydual Phihat;
integration of S22 therefore yields S28 with the actual two time endpoints.
The O(log(1/c)) endpoint range from S15 is a valid bound, and the candidate
retains it in S29. Normal flatness controls only oscillation in P and does
not bound away this common time-dependent level.

Thus SRD supplies a valid new signed raw-source budget with a vanishing
negative-curvature price on each fixed strip. A long-time average requires
new control of the witness radius, quadratic anisotropy, transported normal
support and lower-tail constants. None is implicit in this audit. Likewise
the gradient may jump and its image may be singular; no communication or
original Holder estimate follows solely from the source-free raw identity.
