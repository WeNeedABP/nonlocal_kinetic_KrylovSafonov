# Independent audit of BRR36 — bounded reservoirs and inverse-height rates

21 November 2026. Reviewer: `/root/contact_current`.

**CANDIDATE_VERSION:**
`notes/particle_bounded_resolvent_receiver_and_inverse_rate.md`, Git blob
`ccdb94ff0fec0979e51eb7a9b05972db879b187a`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** A separate research worker read the
complete candidate and reconstructed its semimartingale debit, full joint
generator inequality, lower Student estimate, cap limit, and first-event
normalization. The reviewer read the complete HSP35 v2 source
`fe42198eb3ab21c7ab8715666a791b6ec58385e8`, its matching root audit
`4b7feb677d0406be381122d05ae460d3480e22d3`, and the complete LFR36 source.
This is an independent written mathematical review, not formal verification.

**VERDICT: NO_GAP_FOUND in the declared actual-HSP auxiliary scope.**
The original unrestricted classical-solution target remains open. The
bounded-reservoir statement is a statement about actual limiting auxiliary
receiving heights. It gives neither uniform integrability of prelimit native
heights nor a spatial communication theorem.

## 1. The bounded reservoir really removes the entrance moment assumption

On each finite-mean initial component, HSP gives an actual cadlag
nonnegative process with `H_t-A t` a supermartingale. Local Doob--Meyer
decomposition and the semimartingale formula therefore apply to

    f_R(h)=R h/(R+h),       0<=f_R<=R,       0<=f_R'<=1.

The discontinuous concavity remainder is exactly

    D_R(h,h')=R^2(h'-h)^2/[(R+h)^2(R+h')].

The continuous quadratic term and the compensator of the decreasing
finite-variation part have the favorable signs. Stop the martingale and
the total variation first. Nonnegativity of the terminal reservoir and
Fatou for each nonnegative debit then give B2, including every actual
height jump and the true endpoint. Testing against bounded nonnegative
past-measurable functions gives its conditional form. Summing the ORIGINAL
masses of the finite-mean components costs at most `R+A delta`, regardless
of whether the mixture has a finite mean or a finite logarithmic moment.

This argument uses the actual height semimartingale. It never identifies
the separate state argument of HSP's singular random measure with the
instantaneous particle state. The latter identification would be an extra
unproved assertion; it is not needed here.

The elementary two-region proof of B3 is valid. If
`h'>=2 max(h,R)`, then `h'-h>=h'/2` and `R+h'<=3h'/2`, giving
`D_R>=f_R'(h)h'/6`. Otherwise `h'<2(h+R)` and
`f_R'(h)h'<=2R`. Thus the receiving ORIGINAL height is retained.

## 2. Predictable sender thinning preserves the exact receiving product

For bounded compactly supported probability density `rho`, the bound
`|u-v|<=C_rho <v>` on its support pays

    j(v)rho(u)<=lambda |u-v|^(-d-sigma),
    j(v)=c0 <v>^(-d-sigma).

The extra factor `f_R'(H_pre)` is predictable and depends only on the
sender. Independent marking therefore leaves the selected compensator

    j(V_pre) f_R'(H_pre) rho(u)du dt.

The same factorization survives restriction to the FIRST selected event:
the indicator of no earlier selected event is predictable. It changes
the source measure but has no receiving-velocity dependence. There is no
claim of independence between the receiving velocity and receiving height.
The parent's physical and height paths, all unselected jumps, and the
descendants after a selected birth remain unchanged.

Conditional on the parent path, the expected selected height sum is the
sum of `p0 f_R'(H_pre) H_post`, with `0<=p0<=1`. Apply B3 termwise.
The debit sum is bounded by the sum over ALL actual height jumps; the
remaining count has compensator `int j(V_t)dt<=c0 delta`. This proves
B6, including physical jumps for which the height does not change. At
such a jump its debit is zero but B3 still bounds the selected height.
The finite selected rate permits monotone passage from finite mark
subchannels. No source--receiver symmetry of the original row is used.

## 3. The full joint inverse-power inequality has the claimed sign

Fix the bounded height cap `H_M=M H/(M+H)`, put `U=R+H_M`,
`g=(R/U)^beta`, and `q=1/(beta+1)`. For a joint jump set
`a=K'/K`, `y=U'/U`. The function

    a y^(-beta)-1+beta(y-1)

has its unique minimum at `y=a^q`, where its value is
`(beta+1)(a^q-1)`. This proves B7 for every positive pair `(a,y)`.
Restricting the physically admissible receiving height only increases
the infimum.

Subtract `g'(H_M) K A_u H_M` from the COMPLETE joint generator of
`K g`. All height linear compensators cancel, even though `H_M` is
itself nonlinear in HSP's compact height coordinate. The remaining
physical compensator agrees exactly with the one in

    (beta+1) g K^(1-q) L_k(K^q),

because `(beta+1)q=1`. Pure vertical jumps give the convex nonnegative
remainder with `a=1`. The vertical continuous quadratic contribution
has coefficient `g''>=0`. HSP's stated control closure excludes both a
physical diffusion and a mixed physical-height continuous covariance.
Finally `g'<0` and `A_u H_M<=A` give the source term in B8 with the
correct lower-bound sign.

For a singular control, physical coordinates are fixed. The same convex
chain rule gives

    B_u(Kg)>=K g'(H_M) B_u H_M>=0.

This inequality holds at EVERY admissible singular source/control.
It may therefore be integrated against the actual singular random
measure, with its separate state argument fully retained. B9 does not
need singular path support or a downward-only vertical jump measure.

## 4. The heavy-tail lower estimate is uniform in small exponents

For `W_b(v)=<v>^(-b)` and `0<b<=m`, direct differentiation gives

    |D^2 W_b(v)|<=C_m b W_b(v).

Values within a unit distance of `v` are uniformly comparable with
`W_b(v)`. Evenness of the SOURCE row consequently bounds the paired
small-mark contribution from below by
`-C_m b W_b(v) int_(|w|<=1)|w|^2 nu(dw)`.

For `|w|>1`, only receivers with `<v+w>/<v>>1` contribute a negative
increment. If this ratio is `r`, then

    1-r^(-b)<=b log r<=C b[1+log(1+|w|)].

The right side is integrable against the full stable outer tail for
every `sigma>0`. This proves B10, including the range `b<=d`. There
is no need for integrability of `W_b` over all velocity, since only its
negative relative generator is bounded here. This is materially
different from CPH36's TWO-SIDED Student estimate, which does require
`b>d` and an upper tail exponent bound.

Taking `b=mq` cancels the potentially large prefactor:
`(beta+1)b=m`. Thus B11 and the beta-independent physical part of B12
are valid. The remaining source price `beta A/R` is explicitly retained.

## 5. Cap removal and honest stopping require no hidden height moment

At fixed M, the candidate's tests are bounded and have bounded full
physical generators. HSP's transported cutoff/activity argument extends
them from the compact core. The mixed cutoff error is paid before
removing the cutoff; the singular sign is pointwise on its own support.
Consequently the integrating-factor process in B12 is a bounded
submartingale on each finite strip, up to its explicitly finite factor.

For fixed R and beta, `g_M(H)=(R/(R+H_M))^beta` decreases pointwise to
`g(H)`. The convergence is also uniform on `[0,infinity]`: on `H<=L`
it is ordinary uniform cap convergence, while on `H>L` both functions
are small after taking M and then L sufficiently large. For B13 it
suffices to pass the bounded conditional submartingale inequality
directly by bounded convergence. This avoids a need to identify any
limiting singular defect, and requires no positive entrance moment.

Apply the bounded conditional inequality at the honest stopping times
`S` and `S+r`, and divide by the known integrating factor at S. This
gives B13 without a Markov assumption. Componentwise bounded inequalities
can be recombined for a countable HSP mixture. The permitted time buffer
and any genuine exit terms remain necessary.

## 6. Positive first mass, descendant normalization, and the power variant

Integrating B13 with `beta=2` gives B14. Values just before the jump and
the cadlag values agree for ordinary-time integration. If tau is the
first selected event, bounded selected intensity implies

    E[N|F_S]
      =P(N>=1|F_S)+E[(N-1)_+|F_S]
      <=(1+c0 delta)P(N>=1|F_S).

The compensation after tau includes its true remaining interval. It
does not assume a Poisson rate independent of the parent. Combining
this with B14 proves the strictly positive B15 because `H_S,V_S` are
finite almost surely. A uniform numerical lower bound over arbitrary
entrance laws is correctly NOT claimed. B6 then pays the unnormalized
first-birth height; division by its actual positive mass gives a finite
mean for the normalized first cohort. Honest post-birth optional sampling
uses the original retained cohort and unchanged descendants.

The power-reservoir formula B16 is valid as well. For `r>=4`, restricting
the displayed integral to `[1,2]` yields the stated `r/4` lower bound:
`r-u>=r/2` and `int_1^2 u^(p-2)du>=int_1^2 u^(-2)du=1/2`.
The source moment in B17 follows from the concavity inequality for
`phi_p`, whose derivative is at most one. Its divergence as `p` tends
to one reflects a vanishing concavity debit and is not suppressed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked B1--B17 in the stated realized
HSP setting, including arbitrary finite-a.s. mixture entrances, full
stable marks, nonlocal singular state arguments, actual receiving
heights, and first-event mass. This audit does not re-prove HSP's
finite-stage construction, native trace premise, or FSR's general
marking construction, and it does not identify prelimit receiver marks.
Combining this paid source with CPH36 still leaves an actual spatial
communication or height-decrement estimate to prove.
