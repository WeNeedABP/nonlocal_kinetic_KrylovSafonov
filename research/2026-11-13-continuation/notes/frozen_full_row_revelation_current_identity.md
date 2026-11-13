# Frozen full-row revelation and the exact retained-half native current

Date: 2026-11-13. Author: /root/current_bound.
Abbreviation: FRR.
Version 2. The even-row first version is frozen at Git blob
cc6fa27217a2db53c0e3dabc3fdfa1392bb5a9fe and is preserved at
../versions/frozen_full_row_revelation_current_identity_v1.md.
Status: complete auxiliary identities with a full-Levy regularization proof.
Version 1 received scoped independent audit 951f845b61d87ea0c4d35494dd582b2afad68899.
The new general-triplet and exact retained-half identification below require
a separate audit. No native closing inequality is claimed.

The new calculation replaces a separate coefficient label for every jump
mark by ONE random element recording the entire row. Conditional observation
through that row gives an exact signed current identity. The information
potential is bounded by the ordinary binary risk, independently of the
number of radial or angular features. This resolves the mark and refit
algebra only inside the specified row-frozen auxiliary evolution. It does
not identify that evolution with the native copy family.

## FRR1. The frozen marked channel

Let (U,F,R) be a joint random element, U in R^m, 0<=F<=1, and R in a
standard Borel space. Let k(R,w) be jointly measurable, even in w, and

    0<lambda0<=k(R,w)<=Lambda0,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

Fix a linear map L:R^d->R^m. Given R, let Y_a^R be the homogeneous
symmetric Levy process with exponent

    E[exp(i xi.Y_a^R)|R]
      =exp[-a int (1-cos(xi.Lw))k(R,w)nu(dw)].

It is independent of (U,F) CONDITIONALLY on R. It can be constructed
jointly by thinning one independent upper Poisson measure, with the
symmetric compensated small-jump limit. Bounded k gives the usual finite
small-jump second moment and finite large-jump rate uniformly in R.
Only the initial row is used throughout this auxiliary evolution;
k is not reevaluated at the displaced state.

Let G be independent with a positive smooth probability density S such that

    |grad S|<=C_S S,       |D^2 S|<=C_S S.            (FRR1)

A fixed scaled multivariate Student density is one explicit choice.
Define

    O_a=U+G+Y_a^R,
    u_a(o)=E[F|O_a=o],
    v_a(o,r)=E[F|O_a=o,R=r].

All posteriors are taken under this SAME row-dependent observation.
Let

    I(a)=E[u_a(O_a)^2],
    J(a)=E[v_a(O_a,R)^2],
    Q(a)=J(a)-I(a),
    r(a)=E[(F-u_a(O_a))^2].

Conditional Pythagoras gives exactly

    Q(a)=E[(v_a(O_a,R)-u_a(O_a))^2],
    0<=Q(a)<=r(a).                                  (FRR2)

There is no entropy or cardinality bound on R. In particular R can encode
all physical mark coefficients. The upper bound concerns information
about the ONE bounded field label F, rather than a sum of squared row
coordinates.

## FRR2. Exact current and row-conditioned dissipation

Write Delta_w f(o)=f(o+Lw)-f(o). Define the old-posterior marked current

    T(a)=E int k(R,w)
       [2(F-u_a(O_a)) Delta_w u_a(O_a)
                         -(Delta_w u_a(O_a))^2]nu(dw). (FRR3)

The marks in k(R,w) and Delta_w are literally the SAME w.
For the linear term, the integral is read with symmetric paired marks.
Define

    D_R(a)=E int k(R,w)
          |v_a(O_a+Lw,R)-v_a(O_a,R)|^2 nu(dw)>=0.    (FRR4)

Then

    I'(a)=T(a),              J'(a)=-D_R(a),          (FRR5)

and consequently

    T(a)=-Q'(a)-D_R(a)<=-Q'(a).                      (FRR6)

For every finite 0<=a0<a1,

    int_a0^a1 T(a)da
        =Q(a0)-Q(a1)-int_a0^a1 D_R(a)da
        <=Q(a0)<=r(a0).                             (FRR7)

This is a signed integral. No bound on the integral of T_+ is claimed.
The native retained-half residual is identified in FRR3 below by choosing
the exact positive residual row. One must not confuse the full native
passive current with that retained-half residual.

### Direct derivation with finite marks

First restrict nu to a symmetric finite annulus. Conditional on R=r,
both conditional densities p_r and q_r=p_r v_r solve the SAME constant
coefficient convolution equation with generator

    B_r f(o)=int [f(o+Lw)-f(o)]k(r,w)nu(dw).

Differentiating integral q_r^2/p_r and changing variables in the gain
terms gives

    d_a int q_r^2/p_r
          =-int p_r(o) int k(r,w)|Delta_w v_r(o)|^2nu(dw)do.

Average over R to obtain J'=-D_R. This is ordinary common-channel Brier
dissipation in each revealed row.

The unconditional p=int p_r Law(R)(dr) and q=int q_r Law(R)(dr) have
the actual incoming row-weighted gains. Differentiating integral q^2/p
uses the scores 2u and -u^2. A change of variable by Lw gives

    I'=E int k(R,w)
          [2F(u_a(O_a+Lw)-u_a(O_a))
                     -(u_a(O_a+Lw)^2-u_a(O_a)^2)]nu(dw),

which is exactly FRR3. Subtracting the two identities proves FRR6.
The receiving-predictor terms have not been dropped: they are included
in the difference between the two optimized informations J and I.

### Passage to the full Levy row

Convolution by S preserves FRR1 for every conditional p_r and for p.
The corresponding numerator derivatives obey the same relative bounds
because 0<=F<=1. Quotient differentiation therefore gives uniform
bounds on the first and second derivatives of u_a and v_a, independent
of r and a on finite intervals.

For small marks, the even paired linear term in FRR3 is bounded by
C |Lw|^2, as is its squared-increment term. The integrand in FRR4 is
bounded by C |Lw|^2. For large marks all posterior values are in [0,1],
so the integrands are bounded by a constant. Hence both full generators
are dominated by

    C min(1,|w|^2) nu(dw),

with an integrable right side. The same derivative bounds justify
differentiation of the conditional density formulas and integration in
R, or equivalently passage from paired finite annuli in their weak
generator identities. Bounded convergence gives FRR5 at ordinary
derivative times and FRR7 on every finite interval. No sum over the
coordinates of an infinite row label appears.

The conditional densities and their derivatives may be chosen jointly
measurable using the explicitly constructed conditional noise law and
the convolution by S. Statements at exceptional conditional rows are
irrelevant under Law(R); arbitrary Borel versions there do not change
any identity.

## FRR2b. General frozen Levy triplets, including the natural odd part

The even-row assumption is not necessary for the information identity.
Let R instead carry a Borel family of Levy measures M_R on R^d minus
zero and drift vectors b_R with

    sup_R [|b_R|+int min(1,|w|^2)M_R(dw)]<infinity.    (FRR9)

Use the fixed mark truncation 1_{|w|<=1} and conditional generator

    B_R phi(o)=Lb_R.grad phi(o)
      +int [phi(o+Lw)-phi(o)
            -1_{|w|<=1}Lw.grad phi(o)]M_R(dw).        (FRR10)

Construct the conditional noise from this literal triplet. Then FRR2,
FRR5--7 hold with

    T=E {2(F-u) Lb_R.grad u
       +int [2(F-u)(Delta_w u
                          -1_{|w|<=1}Lw.grad u)
                            -(Delta_w u)^2]M_R(dw)}, (FRR11)

    D_R=E int |Delta_w v(O,R)|^2 M_R(dw).             (FRR12)

For the conditional information J, the drift and compensation terms
vanish after conditioning on (O,R), since E[F-v|O,R]=0. The jump
square remains with exactly its negative sign. For I the compensator
and drift in FRR11 are retained. Taylor's formula and FRR1 dominate
all terms using FRR9, giving the same full-measure limiting proof.
Neither symmetry nor a uniform stable lower bound is needed here.

A raw principal-value row rho_R(w)nu(dw), whose odd part is O(|w|)
on |w|<=1, is represented by

    M_R(dw)=rho_R(w)nu(dw),
    b_R=lim_(delta down to 0)
                  int_{delta<|w|<=1} w rho_R(w)nu(dw). (FRR13)

This vector is its true canonical drift; it must not be set to zero.
The antisymmetric small-mark estimate makes the limit finite.
FRR11 then agrees with the literal paired principal-value score action.

## FRR3. The exact native residual at auxiliary time zero

Use BRCI and LFB's original fixed-age native population, true stopped live
field F, observed original birth coordinate, and actual ballistic output

    O=X_(L-tau)+tau V_(L-tau)+W_tau,       tau>0.

Fix this physical time and this copy scale. This freezes the actual prior
only for the additional auxiliary parameter a; it does not replace that
prior by an arbitrary one in the following identification.

Write the complete natural row and its common floor as

    Q_nat(w)=q(t,X,V,w) g(V+w)/g(V),
    ell(w)=<w>^(-d-sigma),
    Q_nat(w)>=kappa0 ell(w).

BRCI uses A0<kappa0 and 0<a_*<kappa0-A0, defines the actual sender
G_i from multiplier Q_nat-A0 ell, and writes
Z_i=G_i-a_*ell P_i. Define the positive frozen residual multiplier

    rho_R(w)=Q_nat(w)-(A0+a_*/2)ell(w).               (FRR14)

It is at least (kappa0-A0-a_*/2)ell(w)>0. Let R record this entire
multiplier and its actual canonical drift, and use FRR2b with
Lw=tau w, U=X+tau V, and the base observation density S=k_tau from TBC.
TBC6 gives exactly FRR1 at every positive copy floor. No extra
mollifier or different native observation is required here.

The frozen natural triplets satisfy FRR9 with structural constants.
For |w|<=1, the Student relative score and bounded relative translations
give |Q_nat(w)|<=C and
|Q_nat(w)-Q_nat(-w)|<=C|w|, because the original q is even.
Thus the small-jump second moment and the drift in FRR13 are uniformly
bounded. For the large-mark rate, split the Student convolution into
|w|<=|V|/2 and |w|>|V|/2 when |V| is large. On the first region
g(V+w)<=C g(V), and on the second
|w|^(-d-sigma)<=C g(V). Integrating g(V+w) over the second region
then proves

    sup_(t,x,v) int_{|w|>1}Q_nat(w)nu(dw)<=C.

The bounded-|V| case follows directly from the positive lower bound for
g(V) on that compact set. Subtracting the even positive density in
FRR14 only decreases the large rate and does not change FRR13's drift.
This preserves both the original row's odd small-mark term and its
complete tail.

The native passive current with multiplier Q_nat-A0 ell is

    T_G=Z_B-D_(B,common).

A constant common multiplier a_*ell has current exactly
-D_(B,common), since E[F-u|O]=0. Subtracting HALF of this common
multiplier therefore yields

    T_rho=T_G+(1/2)D_(B,common)
             =Z_B-(1/2)D_(B,common)=H_B.             (FRR15)

This is the exact GAC/LFB residual with its retained half square,
not merely the full passive current.

Apply FRR6 to the conditionally row-frozen noise generated by FRR14.
At a=0, where its observation is precisely the native one,

    H_B= -partial_a Q(0)-D_R(0)<=-partial_a Q(0).      (FRR16)

Moreover the same original live field gives

    0<=Q(0)<=E[(F-u)^2]
                <=int P u(1-u)=B^F.                (FRR17)

The final inequality uses E[F(1-F)]>=0. It does not replace F by
the immutable bit. The formulas extend to each finite nonnegative
cohort by homogeneity, and apply fiberwise in the original observed
birth coordinate before integration. No mass is removed or reweighted.

For a>0, the auxiliary observation is

    X+tau V+W_tau+Y_a^R,

with the physical prior, tau, and R all held fixed. It is neither the
native family obtained by changing tau nor the actual physical law
evolved in time. Therefore FRR16 is an exact instantaneous auxiliary
representation, NOT a bound by -d_tau Q_native. No comparison between
those derivatives is supplied.

For a live field, physical changes of F are still paid by the original
full-kernel live energy, source and true-exit ledger. Those payments
are already separated before H_B is defined. FRR15--17 concern only
that remaining residual and do not modify or discard the paid terms.

## FRR4. The row-revelation potential has a sharp time-switch limitation

Even the whole-row potential Q in FRR2 cannot simply be evaluated at
the current row and differentiated in physical time. The issue is more
severe than a derivative bound: row revelation need not be continuous
in the coefficient under the uniform norm.

Here is an explicit admissible test. In d=1 take a smooth nonconstant
bounded field

    F(v)=(1+epsilon sin v)/2,       0<epsilon<1,

a0 strictly between lambda and Lambda, and sufficiently small delta>0.
The scalar state rows

    k_const(v,w)=a0,
    k_var(v,w)=a0+delta F(v)

are even and lie in [lambda,Lambda]. The second row, viewed as a random
row label at the actual incoming V, reveals F(V) exactly. The first
reveals nothing. Therefore, at any nondegenerate incoming law and
independent positive observation with strictly positive field risk r,

    Q_const=0,                 Q_var=r.              (FRR8)

This remains true for arbitrarily small positive delta, although
||k_var-k_const||_infinity<=delta.

Switch deterministically from k_var before a physical time s_* to
k_const after s_*. These actual processes can be constructed by the
scalar stable time-change for each bounded positive smooth speed and
concatenation at s_*. The full row still has the prescribed stable
bounds, no continuous martingale, and no symmetric-truncation drift.
Take one smooth nondegenerate initial velocity density and an independent
smooth initial position density. Every deterministic switch time is
almost surely a no-jump time. At a fixed positive observation scale,
the field risk is continuous and positive through s_*.

The deterministic field F(v), independent of time and position, is a
bounded classical target-equation solution with source h=-L_k F.
That source is bounded on both sides and at the switch by the full
even second-difference estimate. The equation does not differentiate k.

Thus Q has a downward physical-time jump from r(s_*) to zero, and an
upward jump along a backward diagonal tau=L-s. A claimed inequality

    T_native d tau<=-d_tau Q+b(tau)r d tau+dE

with atom-free native current, clock, and error at that switch fails
on its singleton. The ordinary field drift/bracket integrals have no
atom paying this new row-revelation jump. This is the same structural
no-atom test as WPR, now applied to the dimension-free full-row potential.

This test is for the original even-row class used in FRR1. It is not
claimed to give this exact jump for the constrained natural-row encoding
in FRR14, which additionally records the Student multiplier. In particular
it is not a sharp native near-bit family or a counterexample to the target.
It does not exclude a causal potential using additional structure of
the folded-Pucci row. It does exclude silently replacing
the frozen auxiliary derivative in FRR6 by a physical-time derivative
for a general measurable row.

## FRR5. Exact remaining action

The whole-row method eliminates the infinite-label summation and refit
obligations within one explicit auxiliary semigroup. FRR15--17 also identify
its derivative with the exact native retained-half current at auxiliary
time zero, including the natural odd drift and full tails. The remaining
question is an actual comparison or causal construction that transfers
this auxiliary derivative to the SAME native observation family without
introducing unpaid row variation or a different coarse endpoint.

Any such transfer must preserve the source law and the physical live
field, use the full original row, retain the common defect, and justify
the actual fine trace. No transfer with those properties is proved here.

Frozen sources:

- CRP, research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md,
  3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5.
- WPR, research/2026-11-09-signed-current/notes/coefficient_risk_refit_and_time_switch_test.md,
  14c9dacc02e6e0e34e5cca846a994f94bd2bdc65.
- FIS, research/2026-11-03-window/alternative_full_row_information_split_and_spatial_cancellation.md,
  df0875f018aeacf1cc384dd48cc7ffca13bf2efb.
- CGD, research/2026-11-10-transport/notes/regularized_color_gradient_defect_and_floor_independent_live_payment.md,
  339b9379c796492031a1436546be9062e866fc4d.

- BRCI, research/2026-11-10-transport/notes/bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- LFB, research/2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- TBC, research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
