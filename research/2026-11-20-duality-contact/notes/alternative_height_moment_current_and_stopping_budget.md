# HMC35 — Height moment currents, genuine receiver tightness, and stopped budgets

20 November 2026. Author: /root/duality_alternative.
The rational height lift and its source cancellation were proposed by /root.
**Conditional compactness theorem for the actual augmented experiments;
independent audit requested.** The unrestricted target remains open.

Exact physical-current input: FMC35 v2,
original_complete_relative_moment_current_compactness_v2.md,
1d723af2330db2f5f3102094df25ec09816c494b.
The existence, legal-domain exhaustion, original-tail restoration, and
dynamic-feature identities of the finite-stage experiments are assumptions
here. This note proves what their height estimates preserve. It does not
declare a globally Borel varying height to be a smooth admissible feature
without the required finite-stage construction.

## H1. Exact hypotheses and the height coordinates

Use the actual finite-stage source probabilities mu_n(t), common Poisson
center, and compatible original rows from FMC. On each legal source let
the ORIGINAL nonnegative height F_n obey

    P_(k_n) F_n <= A-B_n,       B_n>=0,       A>=0,       (H1)

with all original receiving values retained. P=partial_t+v.grad_x+L.
The common center has row lambda_0, and k_n>=lambda>lambda_0.
Let U_n dominate the source first height moment and physical tightness
cost, with the uniform stopped/maximal bounds of FMC:

    <mu_n,F_n><=C U_n,
    P(sup_live U_n>M)<=C Q/M.                           (H2)

The true exit value is included. Legal intervals exhaust with probability
tending to one as in FMC F3. All processes below are frozen at the true
exit and then extended constantly beyond T. This makes the terminal
value a genuine part of the convergence-in-time law. Every source time
integral below has the live indicator 1_(t<tau_n); every shared stochastic
integral has 1_(t<=tau_n), including the real exit jump, as in FMC F3.
When writing a global frozen identity with the term At, include the
nonnegative padding A dt after tau_n in its increasing cost. That padding
vanishes in probability in the exhausting limit and is not original birth.

For positive rational R define

    f_R(h)=Rh/(R+h),       f_R'(h)=R^2/(R+h)^2.         (H3)

Include dynamic targets Y_(n,R) for <mu_n,f_R(F_n)> and targets for
<mu_n,psi f_R(F_n)> for a fixed countable dense family of compact smooth
physical psi, together with FMC's unchanged physical separating family.
At stage n only finitely many new height coordinates are required;
every fixed coordinate is eventually included. Choose the penalty
diagonal so that for every fixed coordinate

    sup_t |target-actual source moment| <= eta_(n,R,psi)
                                             sqrt(sup_t U_n),
    eta_(n,R,psi)->0.                                 (H4)

The right side tends to zero in L1 as well as in probability:
the weak-L1 maximal bound in H2 gives a uniform bound on
E sqrt(sup U_n). Fixed coordinate weights are absorbed in eta.

The dynamic target uses the EXACT full source generator and the
EXACT shared receiving increment. In particular

    dY_(n,R)=<mu_n,P f_R(F_n)>dt+dM_(n,R),
    dM_(n,R)=int <mu_(n,-),Delta_w f_R(F_n)>
                                      [N-lambda_0 nu dt]. (H5)

No receiver is evaluated at a barycentric mean. Smooth source cutoffs
and exterior feature corrections, if needed, have to be paid before
H5 is invoked. Errors tending to zero in expected total variation
may be added without changing the conclusions.

Assume E Y_(n,R)(0)<=H_0+o_n(1), uniformly in fixed R; for a height-zero
entrance H_0=0. The natural budget below is Q_h=H_0+AT.

## H2. The exact rational defect and an original source reserve

For h,h'>=0 put

    D_R(h,h')=f_R(h)+f_R'(h)(h'-h)-f_R(h')
             =R^2(h'-h)^2/[(R+h)^2(R+h')].             (H6)

Direct algebra also gives

    |f_R(h')-f_R(h)|^2
       =[R^2/(R+h')] D_R(h,h') <= R D_R(h,h').         (H7)

These identities retain the sign and the actual receiving height.
The original chain rule is

    P f_R(F_n)=f_R'(F_n) P F_n - D_(n,R),
    D_(n,R)=int D_R(F_n(a),F_n(a+w))k_n(a,w)nu(dw).

Consequently the NONNEGATIVE original cost

    C_(n,R)=A-P f_R(F_n)

satisfies, pointwise at legal sources,

    C_(n,R)>=A[1-f_R'(F_n)]
                     +f_R'(F_n)B_n+D_(n,R)>=0.         (H8)

Taking expectations in H5 at any honest bounded stop, using H4 and
the nonnegativity of the actual source moment, gives

    E int_0^tau <mu_n,C_(n,R)>dt
             <=H_0+A E tau+o_n(1).                    (H9)

The error is controlled by the L1 supremum mismatch, so this is a
stopped estimate, not just an ordinary-time estimate. Localize the
finite-stage martingale first and remove the localization by the
following quadratic bound:

    E <M_(n,R)>_T
       <=lambda_0 E int int <mu_n,|Delta f_R(F_n)|^2>nu
       <=(lambda_0/lambda) R E int <mu_n,D_(n,R)>
       <=C R(Q_h+o_n(1)).                             (H10)

In particular the localized martingales are uniformly L2 and the
localization in H9 is legitimate. For fixed R, Y_(n,R) has uniformly
bounded expected total drift variation and martingale L2 norm. It is
a uniformly integrable quasimartingale family. There is no estimate
uniform in R for its quadratic variation, and none is needed.

## H3. Physical-height products need no native derivative bound

For a fixed bounded smooth physical psi with bounded P psi and
Gamma_k psi uniformly over the row class,

    P[psi f_R(F_n)]
      =f_R(F_n)P psi +psi P f_R(F_n)
                          +Gamma_k(psi,f_R(F_n)).       (H11)

The full original cross term obeys

    E int |Gamma_k(psi,f_R(F_n))| dmu_n dt
      <=[E int Gamma_k psi dmu_n dt]^1/2
        [E int Gamma_k f_R(F_n)dmu_n dt]^1/2
      <=C_psi sqrt(T R Q_h)+o_n(1).                   (H12)

Since 0<=f_R<=R and P f_R=A-C_(n,R), H8--H12 bound the expected
absolute drift of every product target, uniformly in n at fixed R,psi.
Its martingale quadratic variation is bounded by

    C ||psi||_infinity^2 R Q_h+C_psi R^2 T+o_n(1),     (H13)

using
|Delta(psi f_R)|^2<=2||psi||^2|Delta f_R|^2
                                      +2R^2|Delta psi|^2.
Thus all fixed product coordinates are uniformly L1-quasimartingale
and L2-martingale families. No uniform derivative of F_n has entered.

## H4. A cadlag augmented probability current

Set

    mu_tilde_n(t,da,dh)=mu_n(t,da) delta_(F_n(t,a))(dh). (H14)

Its physical marginal is the genuine source probability. H2 and FMC
give compact containment of these probabilities in physical phase
times [0,infinity), uniformly over the whole frozen time interval in
probability. The first height moment bound is used for this assertion;
a bounded family of truncated height moments alone is not asserted
to provide whole-path compact containment.

The functions 1 and f_R, R positive rational, separate finite measures
on [0,infinity): f_R/R=1-R/(R+h) gives the Stieltjes transform, whose
uniqueness follows, for example, by its Laplace representation and
uniqueness of Laplace transforms. Products with the physical
separating family therefore determine the joint probability.
On each compact set of probabilities their moment map has a uniformly
continuous inverse.

Apply Meyer--Zheng compactness to every finite vector of product
targets, jointly with FMC's physical path, the bounded continuous
past-control coordinates, each annular Poisson counting coordinate,
and the increasing cost coordinates
int_0^. <mu_n,C_(n,R)>ds. A countable diagonal and compact containment
give a probability-valued limit mu_tilde_t, cadlag for the weak
probability topology, in convergence-in-time law. One elementary
description of this last step is useful: all countably many limiting
moments are cadlag; at almost every time they represent a probability
in a common compact containment set; their one-sided limits therefore
represent probabilities too, uniquely, by the continuous inverse.
This constructs the joint weak-cadlag version.

The physical marginal is FMC's same mu_t. H4 identifies, first at
almost every time and then by right continuity for every time,

    Y_R(t)=<mu_tilde_t,f_R(h)>,
    Y_(R,psi)(t)=<mu_tilde_t,psi(a)f_R(h)>.             (H15)

The finite-dimensional convergence assertion used here is only the
full-Lebesgue-set subsequence assertion of Meyer--Zheng. It does NOT
assert convergence at arbitrary prelimit stopping times.

Primary source check: P. A. Meyer and W. A. Zheng, "Tightness criteria
for laws of semimartingales", Ann. IHP B 20 (1984), 353--372,
https://www.numdam.org/item/AIHPB_1984__20_4_353_0.pdf .
Theorem 4 (printed pp.360--362) gives quasimartingale compactness;
Theorem 5 (p.365) gives finite-dimensional convergence on a full
Lebesgue set; Theorem 11 (p.368) preserves uniformly integrable
martingales. Their arguments apply to finite joint coordinate vectors
and past tests; a countable diagonal gives the present family.
This is the precise external compactness input, rather than a claim
that weak convergence preserves stopping-time evaluation.

## H5. Joint supermartingale budgets survive, including new stops

Write A_(n,R)(t)=int_0^t [A-1_(s<tau_n)<mu_n,P f_R(F_n)>]ds,
a nondecreasing process. It is the original C_(n,R) cost while live,
with the declared nonnegative A padding after the stop.
At fixed R, H5 reads

    Y_(n,R)(t)-At+A_(n,R)(t)
                                  =Y_(n,R)(0)+M_(n,R)(t). (H16)

The L2 bound H10 gives uniform integrability of the martingale
coordinate at every deterministic time. Passing H16 jointly with
the physical/current/control history therefore yields the same
identity with a martingale and a nondecreasing adapted limit A_R,
possibly with an entrance cost and with additional height noise.
Equivalently, and sufficient for what follows, Y_R(t)-At is a
supermartingale in the JOINT limiting canonical filtration. Past
tests involve all retained coordinates, not only Y_R's own history.
The right-continuous augmentation preserves this property.

If initial layer mass is present, retain it as an entrance debit.
The expected entrance height plus that nonnegative debit is at most
H_0. The construction does not assert that MZ convergence preserves a
prescribed positive initial height pointwise. At H_0=0, nonnegativity
forces the entrance height to be zero.

For every bounded stopping time tau of this joint filtration,

    E <mu_tilde_tau,f_R(h)> <= H_0+A E tau.             (H17)

Now let R increase through positive integers. The functions f_R
increase to h. At deterministic times their expectations remain
bounded. The nonnegative supermartingale
<mu_tilde_t,h>+A(T-t), initially defined via monotone convergence,
has a cadlag right-regularized supermartingale majorant.
Indeed weak right continuity of mu_tilde and lower semicontinuity
of h imply, pathwise,

    <mu_tilde_t,h> <= liminf_(s downarrow t)<mu_tilde_s,h>.

Taking right limits through a countable dense good set gives a
single cadlag supermartingale dominating the displayed height mean
at ALL times. Optional sampling of that majorant proves

    E <mu_tilde_tau,h> <= H_0+A E tau                  (H18)

for every bounded joint-filtration stopping time. This proof uses
the limiting supermartingale; it never passes a discontinuous
prelimit stop through the MZ topology.

This is a budget for stops of the common CENTER/CURRENT filtration.
It is not yet a theorem about the first-height-exit time of an
individually sampled atom. An augmented particle superposition that
retains these height coordinates would be needed for that stronger
interpretation. A physical weak current alone does not supply it.

## H6. Original receiver heights are tight on every finite mark channel

Keep a finite original mark annulus A_w and the genuine marked measures

    Pi_n(dt,da,dh,dw,dh')
      =1_(t<tau_n)dt mu_n(t,da) k_n(t,a,w)nu(dw)
             delta_(F_n(t,a))(dh)delta_(F_n(t,a+w))(dh'). (H19)

The physical receiver is exactly a+(0,w). All its original heights
are present. No receiver is replaced by an envelope value.

For M>0, direct use of H6 gives

    h<=M, h'>=2M  =>  D_M(h,h')>=h'/24.                (H20)

Thus H9 pays a TRUE first receiving-height moment from low-height
sources:

    limsup_n E int_(h<=M,h'>=2M) h' dPi_n
                                      <=24 Q_h,       (H21)

over all original marks for which the finite-stage identity holds.
This does not assert a global receiving first moment over high
sources, or uniform integrability of the moment in H21.

For a global annular tail use R=L, split h>L/2, and note that
D_L>=h'/18 when h<=L/2 and h'>=L. The original source height bound
(or H9 with a comparable truncation) gives

    limsup_n E Pi_n(A_w; h'>=L)
          <=C[1+Lambda nu(A_w)T]Q_h/L.                (H22)

At a finite stage the small mismatch errors disappear with n for
each fixed L. Source phase, source height, mark and receiver height
are therefore jointly tight on every fixed annulus. A diagonal
retains an honest full sigma-finite receiver measure Pi.

Its source/mark marginal is the actual limiting source-row measure
from the augmented FMC occupation, with a predictable row between
lambda and Lambda and increment evenness. Its physical receiving
coordinate is a+(0,w). Conditional receiving heights may be a
nontrivial kernel over the source height; no deterministic height
map is invented.

Every nonnegative continuous truncated test of
D_R(h,h') passes by weak convergence on an annulus. Monotone
exhaustion then retains the full original D_R budget. Receiving
height mass does not escape to infinity on finite channels, by
H22; an unbounded receiving COST may still leave a nonnegative
dissipation defect. The two statements are different.

Similarly retain the nonnegative birth cost measures
B_n dt mu_n marked by their true source height. H8 controls their
f_R'(h)-weighted masses. On every finite height region they are
tight after the physical localization; their positive limit, including
possible concentration in time, is dominated by the corresponding
A_R cost. Letting R increase recovers the entire finite-height birth
cost by monotone convergence. Birth cost escaping to infinite height
is only a favorable lost dissipation; it is not assigned to a false
ordinary source representative.

## H7. Joint lower traces extend to the limiting stops

Suppose a separately proved native epigraph statement supplies a
jointly lower-semicontinuous extended height H_*(t,a), and every
convergent sequence of original source or recorded receiving triples
with bounded height satisfies

    h>=H_*(t,a).                                      (H23)

Then the closed epigraph supports the limiting source occupation
and every Pi annular receiver. Since mu_tilde is weak-cadlag, its
source support condition extends from almost every time to EVERY
time by approaching from the right through the full-measure set,
using closedness of the epigraph and compact height localization.
At T use the retained frozen terminal coordinate and the corresponding
terminal lower-trace hypothesis; an exterior time extension is not
silently assumed.

Consequently the same support condition holds at every bounded
joint-filtration stopping time, and H18 gives

    E <mu_tau,H_*(tau,.)> <= H_0+A E tau               (H24)

when H_* is nonnegative, or the corresponding bound after its
explicit lower floor is included. The exact source of H23 must be
checked separately for the native height used. Neither MZ compactness
nor weak source-row convergence manufactures that epigraph statement.

## H8. What may concentrate, and the remaining physical obligation

There is NO uniform estimate here making

    E int_(|w|<r) Gamma contribution of f_R(F_n)

vanish as r tends to zero uniformly in n. The paid height energy may
concentrate on physical marks w->0. A limiting height martingale can
therefore have extra noise invisible to the physical jump coordinate.
There may also be concentrated negative finite-variation height costs.
Only the latter are automatically downward. Calling ALL possible
height defects downward would be incorrect.

These defects preserve the nonnegative height supermartingale budget
and the finite-annulus original receiving measures. They do not justify
an exact shared-Poisson height equation or an individual augmented
particle path. The established gain is a genuine augmented CURRENT
with stopped mean-height control and original receiver tightness.
Constructing a particle realization with this supermartingale height,
or using the current-level stopped budget directly in communication,
remains a separate mathematical action.
