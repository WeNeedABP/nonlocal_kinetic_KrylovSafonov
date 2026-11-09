# Genuine deterministic sources preserve the pointwise folded native family

Date: 2026-11-09 UTC. Authors: `/root` and `/root/cohort_decoder`.
Abbreviation: FSA.
Status: **auxiliary actual-source and common-family extension; independent
audit requested.** The underlying FPR row and profile remain fixed. No
uniform transition regularity or spatial-overlap theorem is asserted.

Frozen inputs: FPR `7c1ff7b4ed5a69584c75f81e158f04698308def3`, independently
audited at `7b5937872c29589b921b3048a48f503e08561798`; FHC
`61ab2f0e0d4518f56a95b69403bbf3992af91323`, independently audited at
`116dafab437054a3d4366bc572db1bbf78948b74`; CSP
`b23244dc5c1cf244dd4b8c84efc73e8c115f9217`; AHB
`1f03dfed40ed048469ae409ca9921d6bc36be82c`.

## 1. The fixed common family and the allowed source

Fix alpha and one finite strip [0,T_*]. Use FPR's common Hunt
phase family with its explicit pointwise row q_epsilon(t,z,w),

    lambda/2<=q_epsilon<=Lambda+lambda/2,
    H=d(U),              d(u)=min(u,1-u),
    H-e=H_0-e(0)+M^H-K,
    U=U_0+M+B,
    |dB|<=C_0 dK,        C_0=2Lambda/lambda,
    dK>=(lambda/4)int|delta_w^2 U|nu(dw)dt.             (FSA1)

The deterministic e is FPR's accumulated smoothing debit. For
epsilon(t)=alpha^2/(1+t)^2 its total increase is at most C alpha^2.
The canonical clocks in FSA1 are those of each actual birth law
or initial mixture; no universal Revuz version is assumed.

Let h(t,w) be a deterministic measurable nonnegative increment-even
Lebesgue density on a strict interval before a fixed L<=T_*, with

    h(t,w)<=delta nu(w),
    f(t)=int h(t,w)dw<infinity,
    int_s^t f(r)dr<infinity for every 0<=s<t<L.          (FSA2)

The total integral up to L may be infinite. A finite sum of
deterministic source channels is included, with h their sum and
the SAME bound on the sum. Set

    C_H=4(2+C_0)/lambda,
    0<delta<=1/C_H.                                    (FSA3)

This is the folded/raw-BV margin, not an unverified reuse of the
original immutable-tag TSC margin. It in particular makes h a
true subchannel of q_epsilon nu.

## 2. The old folded concavity clock controls the new source action

Let C^d be the actual concavity compensator of H=d(U) under
the old FPR family. Concave Tanaka and FSA1 give

    dC^d=dK-de+s(U_-)dB,
    0<=dC^d<=(1+C_0)dK,                               (FSA4)

where s(u)=+1 for u<=1/2 and -1 above. Its continuous local-time
part is included. For the nonnegative paired concavity remainder
R_pair from FPR6, the old actual row lower bound gives

    dC^d>=(lambda/4)int R_pair nu(dw)dt.                (FSA5)

Since delta^2 H=s(U)delta^2 U-R_pair, FSA1, FSA4 and
FSA5 imply the useful pathwise MEASURE domination

    int|delta_w^2 H|nu(dw)dt<=C_H dK.                  (FSA6)

It follows that the genuine added even source satisfies

    |L_h H|dt <=(delta C_H/2)dK<=dK/2,
    |L_h U|dt <=(2delta/lambda)dK.                      (FSA7)

The first estimate uses the full folded curvature, not merely
the old tag's receiving fidelity. Every receiving tail is included.

## 3. A phase likelihood, not only a marked likelihood

On a strict prefix [s,t], t<L, define

    Z_(s,t)=exp(-int_s^t f(r)dr)
       product_(s<r<=t, Delta V_r!=0)
        [1+h(r,Delta V_r)/
                   (q_epsilon(r,Z_(r-),Delta V_r)nu(Delta V_r))].
                                                               (FSA8)

Here nu(w) denotes its Lebesgue density. The nonnegative logarithmic
sum is finite almost surely on a strict prefix: the compensator of
the corresponding sum of intensity ratios is int_s^t f(r)dr.
The product is therefore well defined even though the full physical
path can have infinitely many small jumps.

The squared likelihood clock has the deterministic upper bound

    int_s^t int h(r,w)^2/[q_epsilon(r,Z_(r-),w)nu(w)]dw dr
                       <=(2delta/lambda)int_s^t f(r)dr<infinity.
                                                               (FSA9)

The localized square calculation thus makes Z a true positive
finite-prefix martingale of mean one from EVERY birth phase.
Its L2 bound may depend on that strict prefix; no uniform terminal
likelihood bound is used.

Formula FSA8 is also the phase marginal of the usual marked-source
construction. Conditional on the complete phase path, thin each
jump with probability h/(q_epsilon nu), using independent auxiliary
uniforms. If N counts the flags, the marked doubling density is
2^N exp(-int f). Integrating over these independent flags gives
exactly the product in FSA8. The new flagged rate is 2h; thinning
the flags once more with probability one half identifies the
ADDED physical channel h. Consequently the complete new row is

    q_epsilon(t,z,w)nu(w)+h(t,w).                       (FSA10)

It is even, has zero symmetric-truncation velocity drift, and stays
between fixed structural stable bounds. No first absolute moment
of the source's large jumps is required.

Because q_epsilon is an explicit common phase row and h is
deterministic, Z_(s,t) is a Borel multiplicative functional of the
space-time PHASE path. Its factor after a stopping time uses only
that stopped phase and its future path. The jump causing the stop
belongs to the prefix. This is stronger than merely calling a
history-attached marked density a Markov change of measure.

## 4. Common strong Markov continuation before and at the terminal time

Changing each old birth law by FSA8 gives one Borel family on
every strict prefix. The conditional mean-one property and
multiplicativity make these prefix laws exactly consistent.
At a stopping time bounded away from L, Bayes' formula and the
old strong Markov property identify the conditional future with
the new birth law from that same space-time phase. Thus the new
family is common to all initial tags.

For a stopping time rho<L without a fixed separation from L,
localize on {rho<=L-1/n} and use prefix consistency. These events
exhaust {rho<L}; no terminal old-law density is needed for this
argument. It proves the same common strong Markov property on
the whole open interval before L.

The consistent laws extend to a genuine terminal phase as in CSP.
The bound in FSA10 makes the number of |w|>1 physical jumps
finite almost surely on the finite horizon. The compensated
small-jump martingale has bounded quadratic variation expectation
and a terminal limit. Evenness removes its truncation drift.
Thus V_(L-) is finite, X has its kinetic integral limit, and the
phase is defined at L by those limits. There is no terminal jump.
Set every birth (L,z) absorbing at its ACTUAL phase z.

The terminal path is a measurable function of its strict-prefix
path. Passing from prefix cylinder functions to terminal continuous
cylinders and then by a monotone class extends the common
conditional future law to include that endpoint. At a stop equal
to L the absorbing continuation is trivial. The Borel birth family,
normality and strong Markov property are therefore retained on
the closed strip. The dt-density of the new jump compensator
excludes nonzero jumps at predictable stopping times, and the
terminal extension has none. Hence this is again a Hunt family.

If a measurable diagonal family L in [2,3] is required, first use
ONE old FPR family on [0,3] (or a larger fixed strip). Assume the
source h^L(t,w) is jointly measurable in (L,t,w), as for the stated
kernel schedules. The phase likelihoods are then jointly Borel,
and their strict-prefix probability kernels form a measurable
consistent family. The terminal path-limit map supplies the
measurable L family without comparing different diagonal laws or
selecting unrelated old Hunt families for each L.

## 5. Native bounds are proved directly on the changed law

On every strict prefix, the finite-channel product rule gives

    H-e=H_0-e(0)+martingale-K^h,
    K^h=K-int L_h H dt,
    U=U_0+martingale+B^h,
    B^h=B+int L_h U dt.                                (FSA11)

The old path clocks in these identities are retained on an
equivalent strict-prefix law. The change of law does not identify
them with the new concavity compensators. Using FSA7 gives

    dK^h>=dK/2,
    dK^h>=(lambda/8)int|delta_w^2 U|nu(dw)dt,
    |dB^h|<=2(C_0+2delta/lambda)dK^h.                   (FSA12)

Thus K^h is increasing, with both full raw curvature and raw BV
still dominated. The stable upper bound in FSA10 supplies AHB's
range estimate under the NEW law. Optional sampling and the same
square-compensator calculation as FPR give, uniformly in the
strict prefix,

    E K_t^h <=C[D_alpha(T_*)+e(T_*)],
    E(K_t^h)^2<=C[D_tilde+D_tilde^2],
    D_tilde=D_alpha(T_*)+e(T_*).                         (FSA13)

Clipping and the full semimartingale square identity therefore give

    sup_(t<=L)E|F_t-I|+E TV(B^F)+E[M^F]_L
                        +E int_0^L int|delta_w^2 U|nu
                              <=C[D_alpha(T_*)+e(T_*)]. (FSA14)

The full continuous bracket and all source jump energies are
included. Initial tag masses are unchanged because the same
mean-one phase density is used from every initial phase.
Conditional true POST estimates have the same proof, retaining
the deterministic future e increment and the actual receiving
height and range envelope.

The estimates pass to L by the genuine terminal path limit, uniform
range integrability and monotone convergence of the increasing
clocks. The total raw BV is dominated by K^h and therefore has a
finite terminal limit as well. None of these conclusions is obtained
by multiplying an old native expectation by a terminal likelihood.

For summable epsilon, e(T_*)<=C alpha^2. The source rate can have
an infinite terminal clock, for example f(t) proportional to
H(L-t)^(-sigma), without multiplying the old error by that clock.
Only the fixed stable amplitude delta enters the curvature-margin
test FSA3. For several channels their amplitudes must satisfy that
test after summation.

## 6. Scope

FSA applies in particular to sufficiently small deterministic
Student, Yukawa and positive Pearson source densities at their
chosen scales. It preserves a common pointwise phase row and a
common Hunt continuation on the actual finite strip, including
the projective terminal extension. It does not apply a Markov
claim to an arbitrary weak limit, and it does not cover a source
that reads an unretained hidden history merely because its total
rate happens to be deterministic.

The original collision-current, line-time trace and spatial
communication estimates remain separate obligations. A common
phase continuation and a paid native field source do not imply
a quantitative overlap or a uniform Feller modulus.
