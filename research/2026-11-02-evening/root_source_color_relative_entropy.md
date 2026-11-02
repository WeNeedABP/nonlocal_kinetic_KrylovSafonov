# A summable source-color budget with canonical receiving traces

Date: 2 November 2026. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
This is a full-row information budget for actual disjoint jump categories.
It does not remove the frozen-observation variance and transport faces.

Dependencies: EPM; BEM/BQC; the Shannon clock SHC; and FSC
(`root_full_row_colored_source_compensator.md`, frozen
`7df7ac4fa129f15304f942725d401f7f0c3dc31b`). The result below also makes sense
under their explicit common-evolution, honest-marking and compensator premises.

## SCB1. One reverse filtration and all actual source categories

On the same EPM actual law let I be the initial binary label. Use the ONE
reverse future filtration containing the future phase and the honestly
revealed future marks of every category used below. Initial labels are not
inserted into that future filtration. Marking coins do not change phase
dynamics or introduce new physical jumps.

Let N_j, j in a finite or countable set, count mutually DISJOINT finite
categories of the actual physical jumps. Each has a bounded forward intensity
q_j, but no bound is required on their sum. For example, use disjoint finite
annuli and an exclusive category mark at each physical event. No single
physical jump is charged to two categories. Births are buffered from the two
deterministic horizon endpoints.

In reverse time let J_j be the corresponding reversed count and P_j its
predictable compensator. FSC supplies the forward-adapted reflected clock C_j
and its genuine physical-postphase characteristic

    beta_j=E[delta_(t,Z_t)dN_j(t)]
          =E[delta_(t,Z_t)dC_j(t)].                       (SCB1)

All compensators use the SAME reverse filtration. The common reverse label
martingale is Y, with BQC's actual terminal-face extension. Its physical
version is the canonical Bbar; it is not declared a forward martingale.
Write

    L=E B_0^2-E B_T^2,
    L_Sh=E h2(B_T)-E h2(B_0),
    h2(p)=-p log p-(1-p)log(1-p).

BQC and SHC give the exact budgets

    E[Y]_total=L,
    E Q_Sh,total=L_Sh.                                    (SCB2)

The second clock contains the full continuous convex remainder and every
reverse jump KL(Y_r || Y_(r-)), including its proper endpoint convention.

## SCB2. Two colors on the SAME postsource measure

Define red measures and their Radon--Nikodym ratios by

    beta_Nj^1=E[I delta_(t,Z_t)dN_j(t)]=b_Nj beta_j,
    beta_Cj^1=E[I delta_(t,Z_t)dC_j(t)]=b_Cj beta_j.         (SCB3)

Both ratios lie in [0,1]. The second is the color of the CANONICAL source
clock. It is not assigned to an arbitrary ordinary-time Borel representative
b(t,z) on a receiving phase set that ordinary occupation may not charge.

Construct the finite measure on (physical postphase, x, y) by

    Gamma_j = E sum_(r: Delta J_j(r)=1)
          delta_(T-r,Z_(T-r),Y_(r-),Y_r).                 (SCB4)

Its phase marginal is beta_j. Since phase postvalues and Y_(r-) are reverse
predictable, predictable compensation gives, for every bounded Borel F,

    int F(t,z,x) dGamma_j
      =E int F(T-r,Z_(T-r),Y_(r-))dP_j(r).                (SCB5)

Optional projection of I at the actual J_j jumps, and predictable projection
of I against P_j, now identify BOTH conditional first moments:

    b_Nj(t,z)=E_(Gamma_j)[y | t,z],
    b_Cj(t,z)=E_(Gamma_j)[x | t,z].                       (SCB6)

For the predictable projection, E[I F dP_j]=E[Y_(r-)F dP_j]; predictable
atoms are handled with the PREvalue, not the optional postvalue. The source
event expression uses Y_r because the event has actually been observed in
reverse time. This is exactly the distinction whose omission would incorrectly
identify the two colored source measures.

## SCB3. Quadratic and relative-entropy source bounds

Conditional Jensen applied to (SCB6) gives

    int |b_Nj-b_Cj|^2 d beta_j
       <=int |y-x|^2 dGamma_j
       =E sum_(Delta J_j=1)|Delta Y_r|^2.                (SCB7)

Binary relative entropy is

    KL(p||q)=p log(p/q)+(1-p)log((1-p)/(1-q)),

with its lower-semicontinuous extended conventions at zero and one. The
log-sum inequality, equivalently joint convexity in (p,q), gives

    int KL(b_Nj||b_Cj)d beta_j
       <=int KL(y||x)dGamma_j
       =E sum_(Delta J_j=1)KL(Y_r||Y_(r-)).               (SCB8)

These statements require no ordinary receiver density or pointwise outgoing
posterior chain rule. Infinite endpoint values are harmless under monotone
convex approximation: SHC's finite total entropy budget makes the displayed
sum finite in expectation. In particular any forbidden positive-mass endpoint
configuration automatically has zero source measure.

Disjointness of the physical categories is now decisive. Each actual reverse
physical jump contributes to at most one right side. Sum and apply Tonelli:

    SUM_j int |b_Nj-b_Cj|^2 d beta_j <= L,                (SCB9)
    SUM_j int KL(b_Nj||b_Cj)d beta_j <= L_Sh.             (SCB10)

These constants are exactly one, independent of the number of annuli, their
individual intensities, radial oscillations of the coefficients or any phase
density. Continuous reverse information and jumps outside the retained
categories simply remain as nonnegative unused budget. Counting a physical
event repeatedly under overlapping channels would invalidate this conclusion.

For pure initial phase labels B_0=I, SHC further gives

    L_Sh<=2 L log(e/L),       0<L<=1/4.                 (SCB11)

For a general initial posterior the safe bound is L_Sh<=h2(sqrt(L)).
The zero-loss limits are obtained by continuity. Thus the entire countable
source family has vanishing source-color discrepancy in the sharp family.

## SCB4. Predictable physical tests and the precise remaining conversion

For a fixed finite set of categories and Borel physical postphase weights
f_j, Cauchy--Schwarz in the source measures gives

    |SUM_j int f_j(b_Nj-b_Cj)d beta_j|
      <=sqrt(L) [SUM_j int |f_j|^2 d beta_j]^(1/2).       (SCB12)

The same follows for a countable family with finite displayed squared norm.
This is a physical source pairing with a proved radial-count-independent
energy. FSC's rare-error total-variation estimate is a different, sharper
fixed-finite-channel statement when the initial label is pure.

The quantity b_Nj is the actual event color after conditioning on its
receiving phase; b_Cj is the color before reverse observation of that event,
in its canonical source-clock sense. They are not the frozen noisy posterior
and coefficient covariance in BCI. Turning a BCI/FMC current into (SCB12)
still requires the actual future/readout conversion and its transport and
observation faces. The full-floor short-time calibration demonstrates why
one cannot silently identify these quantities or delete those faces.

The next executable use is to test a concrete compensated-current identity
against this source budget. Any candidate must specify its f_j, show the
displayed squared source norm is finite in the declared cutoff order, and
account for the difference between canonical source color and the frozen
observation readout. No target estimate or positive communication gain is
claimed here.
