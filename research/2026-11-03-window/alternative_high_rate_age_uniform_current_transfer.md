# Frequent genuine small sources: uniform age, current, and POST-receiver comparison

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.

A normalized linear age of a high-rate genuine channel is close to one
by an exact shot-noise variance calculation. This gives original-law
information-current transfer UNIFORMLY through zero copy width and all
copy amplitudes, and improves the actual capped POST-receiver error.
The requisite high rate is supplied only by shrinking physical marks.
Its loss of a fixed broad birth/receiver gain is quantified at the end.

## HRA1. One actual constant-rate count, with no path-law substitution

Let N be a genuine source count of one existing full-row kinetic law,
with deterministic compensator nu dt, nu>0. All marks remain original
physical marks. Use the equilibrium-seeded normalized linear age

    W_(nu,eta)(t)=exp(-t/eta)
         +(nu eta)^(-1)sum_(source s<=t)exp(-(t-s)/eta).

The original immutable label I, actual physical path, and every
observation are unchanged. W is NOT declared a likelihood martingale
or a new physical path law. It defines a positive probability-weighted
marginal at each time; its source/reaction terms remain present.

With M_t=N_t-nu t,

    W(t)-1=(nu eta)^(-1)int_0^t exp(-(t-s)/eta)dM_s.

Martingale isometry gives exactly

    E W(t)=1,
    E|W(t)-1|^2=(1-exp(-2t/eta))/(2nu eta).        (HRA1)

It uses only the actual deterministic compensator and unit source
jumps. Independence of N from the physical state or terminal error
is not assumed.

For ANY fixed-time observable Z, including the joint phase, immutable
label, retained history, or an additional common observation,

    ||E[W(t)delta_Z]-Law(Z)||_(total variation norm)
        <=E|W(t)-1|<=(2nu eta)^(-1/2)=:delta_c.    (HRA2)

For observed colored densities this means their SUM of L1 differences.
The bound is uniform in t, the observation width, and its amplitude.
It does not assert consistency of the weighted marginals as an
unmodified path law.

## HRA2. Exact all-four-face information-current transfer

For this subsection retain CST's complete original-law assumptions,
bounded initial velocity, genuine bounded even source marks, the EXACT
reflected kinetic copy, and its legitimate signed spatial-cutoff limit.
Let W_w be the original information current and W_(eta,w) the
unnormalized age current with T_eta=nu W. The source rate nu may vary
between members of the construction, but is finite in each member.

CST's perspective and refit estimates applied to HRA2 give, uniformly
at every physical/copy time,

    |d_eta|/nu<=delta_c,       R_eta<=2delta_c.      (HRA3)

The initial physical-time face is exactly zero. The terminal face
has absolute size at most H delta_c after division by nu, and each
copy face at most T delta_c. The reaction costs at most
3TH delta_c/eta. Thus on [0,T] times [tau0,H], for EVERY tau0>0 and
EVERY finite copy amplitude A>0,

 |W_(eta,w)/nu-W_w|
      <=[H+2T+3TH/eta](2nu eta)^(-1/2).            (HRA4)

The exact exponential factors of the four-face weight have only been
bounded by one. All source and refitting terms are included.
The current is the actual weighted observed-velocity current, including
the copy regression velocity; it is not defined artificially by HRA4.
CST's output cutoff is removed at fixed finite parameters before this
comparison is used.

For fixed T,H and eta<=1, the bound tends to zero whenever

    eta->0,          nu eta^3->infinity.            (HRA5)

There is no relation required between eta and tau0, no small original
binary-risk assumption for the lower face, and no loss as A grows.
HRA4 compares the WHOLE own-information currents. It supplies no
favorable sign for their common value.

## HRA3. A uniform-in-time weight estimate prices actual POSTvalues

Integration by parts in the convolution with M gives

    |W(t)-1|<=2(nu eta)^(-1)sup_(s<=t)|M_s|.

Doob's inequality therefore gives the elementary global bound

    E sup_(t<=T)|W(t)-1|^2<=16T/(nu eta^2).         (HRA6)

This estimate is not asserted optimal in the number of age intervals;
its displayed rate is enough for HRA5 and the application below.

Let A^cap be an actual positive optional receiving clock with total
mass at most two, disjoint from the source count as in WRC. Use its
TRUE receiving POSTmartingale value. For a square-integrable original
martingale U_t and immutable initial I in {0,1}, set
delta_1=E|U_T-I| and delta_2=E|U_T-I|^2. Conditional Jensen at the
actual receiving stops gives

 E int_0^T W(t-)|U_t-I|dA^cap(t)
       <=E[|U_T-I| int_0^T W(t-)dA^cap(t)]
       <=2delta_1+2E[|U_T-I|sup|W-1|]
       <=2delta_1+8 sqrt(T delta_2/(nu eta^2)).      (HRA7)

The last step uses the actual terminal second error and HRA6. If the
martingale is in [0,1], delta_2<=delta_1 gives the simpler bound with
delta_1 in both terms. Clipping the original martingale is not claimed
to preserve its martingale property. The terminal error is NOT factored
from a future count. This is an actual POSTvalue
estimate, stronger in this high-rate regime than bounding the age
pathwise by the total source count divided by eta.

In particular take WRC/PST's residual uniform-ball receiver A_R^cap.
Removing the small source below half the stable floor leaves its same
structural lower receiving rate a_R. Its exact cancellation gives

 int_0^T E[W(t)1_(|V_t|<=R,A_R(t-)<1)
                            |q_R(t,X_t)-I|]dt
    <=a_R^(-1)[2delta_1+8 sqrt(T delta_2/(nu eta^2))]. (HRA8)

The displayed U_t is the genuine UNCLIPPED original state-profile
martingale when that application is made. The receiving predictor
q_R averages its clipped values, whose binary absolute error is no
larger than that of the unclipped POSTvalue. A deterministic bounded forcing
discrepancy D_0 adds at most T D_0 after cancellation, because the
expected weighted receiving clock is at most a_R T. No source-count
independence or inverse-age multiplier is needed for that term.

For bounded source marks with radius at most one, WRC2--3 divided by
nu give the usual velocity and saturated-cap bad-set TIME bounds
uniformly in nu and eta<=T. No birth-count cap is required in HRA8.
Consequently, whenever the same sharp family supplies the actual
budgets delta_1+delta_2<=C alpha, PST's sharp same-time classifier
has the quantitative normalized age-risk bound

 int R_age(t,exp(-S))dt
   <=C[R^sigma S^(-1)(1+(nu eta^2 alpha)^(-1/2))
                         +R^(-sigma)+exp(-cS)],     (HRA9)

in PST's permitted range of classifier parameters, with fixed copy
amplitude and its corresponding logarithmic scale convention.
If nu eta^2 alpha>=1, choosing R^sigma comparable to sqrt(S) gives
the same O(S^(-1/2)) rate as the original direct classifier.
This is a high-rate observation/receiver statement, not a transfer
of a broad source's positive vertical birth mass.

## HRA4. Genuine high rates exist, but only at small mark scale

Suppose the original physical row has lower floor
lambda |w|^(-d-sigma). For r<=1 take Gamma_r uniform on B_r and

    nu_r=(lambda |B_1|/4)r^(-sigma).

Then nu_r Gamma_r(w)<=lambda |w|^(-d-sigma)/4 at every mark.
This is a genuine finite even channel and leaves at least three
quarters of the lower floor for the original remaining marks.
A separate fixed broad receiving/source channel can also be marked
from another quarter of the floor, if desired; it remains an
ordinary internal channel in the weighted population.

Given eta,alpha, one may choose r sufficiently small to meet BOTH
nu_r eta^3->infinity and nu_r eta^2 alpha>=1. The original row and
the original profile do not change; only their genuine marking does.
For example r^sigma=o(eta^3) pays the current comparison, with an
additional smaller radius if the receiver condition requires it.

This flexibility has an exact cost. The physical source quadratic
variation per unit time is

    nu_r int |w|^2 Gamma_r(dw)
           =C_(d,sigma,lambda) r^(2-sigma)->0.      (HRA10)

Its total normalized age-birth quadratic coefficient is
int |w|^2 Gamma_r/eta=C_d r^2/eta, also vanishing under HRA5's
displayed small-radius choice. The POSTkernels at two fixed separated
incoming velocities have no common part once 2r is below their gap.

Thus neither HRA4 nor HRA9 retains FCW/BVW's fixed broad BIRTH
connector. A separate broad residual receiver is lawful and HRA8
uses it, but that does not make it the birth source in the age
population's affine phase balance. Treating it as such would change
the population/source ledger. This is precisely FRT's breadth
obstruction, which HRA does not evade.

## HRA5. New interface and exact remaining obligation

Frequent tiny genuine sources now give a direct own-information
current comparison that is uniform over the entire copy interval,
and a corresponding actual capped POST trace without using a
conditional or substituted physical row. These conclusions hold
even when source-age weights correlate strongly with fine physical
state variables; the global count estimates price that correlation.

The original target still needs a favorable estimate for the SAME
current or a genuine source-to-communication step. Uniform comparison
to the original current is insufficient when both carry the same
positive copy heat. Tiny sources provide no fixed broad vertical
gain, and a disjoint broad receiver has not been promoted to a
positive birth subcurrent. Those are the remaining obligations.

Exact supporting sources:

- CST, `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`, for the actual full-row
  flux realization, exact affine spatial source, and four-face ledger.
- WRC, `alternative_age_weighted_receiver_cap_interface.md`,
  `388afd56a6bba168e8c9702e777c782fc053dc0e`, for the exact residual
  receiving POST cancellation and uniform normalized bad flags.
- FRT, `pairing_fast_source_receiver_scale_tradeoff.md`,
  `5b6b3f21e252c76d986815aa85f7d3db095c2408`, whose complete
  proof was reread; its exact small-mark variance and birth-breadth
  restrictions are retained, rather than treated as removed by the
  high-rate count comparison.
