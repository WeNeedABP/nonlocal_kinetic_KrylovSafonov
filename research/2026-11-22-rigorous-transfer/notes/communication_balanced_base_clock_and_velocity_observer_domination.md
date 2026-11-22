# Exact balanced base clocks and an actual-source velocity observer

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **BVO35**.
Status: **proved actual-law identities and domination;
independent audit requested**.

The independent Poisson balanced law has more structure than a bound on
its total clock. Its auxiliary BASE occupation equals its physical base
occupation minus h times the single true auxiliary-exit distribution.
Its full virtual auxiliary occupation is an explicit velocity resolvent
of the physical occupation. Uniform constant-row estimates then dominate
a Gaussian velocity observation by the actual source-paid auxiliary
occupation plus an honest terminal error of mass h P(auxiliary exit).

The observer acts only in velocity, at the declared scale h^(1/sigma).
This does not identify a smoothed posterior with the original field or
provide a spatial observation/current transfer.

## 1. Exact law, measures, and conventions

Use IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, independently audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Its initial mode is
physical. Each physical piece is the constant-c stable kinetic reference
for a fresh Exp(mean h) duration. If it survives to its observation,
one residual piece with a previously selected CONSTANT full even row a_I
runs for an independent fresh Exp(mean h) duration. In residual motion
calendar time and X are frozen. A surviving residual observation begins
the next physical piece. The entire experiment stops at calendar T or
at its first true source/height/velocity/spatial exit, preserving the
actual terminal receiver. The held residual rows satisfy

    eta0<=a_I(w)=a_I(-w)<=M,

at ALL marks. Every finite-stage row retains the exact stable lower
floor. It does not vary during its held residual piece.

Let n_I be the physical phase occupation while row index I is held for
the forthcoming residual action. Set n=sum_I n_I. Let a be the ACTUAL
auxiliary phase occupation, and m=n+a the whole operational occupation.
These are finite measures on (t,x,v), by IPB's direct clock estimate.
Use an overbar for projection onto the BASE (t,x).

Let kappa be the subprobability distribution of the actual BASE at a
true auxiliary termination. Thus kappa(total)=P(auxiliary exit).
The calendar horizon can only terminate a physical piece. All formulas
below apply separately to each initially colored population as well.

## 2. Exact base-clock equality, including the true auxiliary exit

The physical Poisson compensator gives the phase measure of actual
auxiliary starts with held row I as

    Q_I=(1/h)n_I.                                    (V1)

At such an observation no velocity jump occurs simultaneously almost
surely. Source/height exits are monitored honestly between observations,
and an independent exponential observation has zero probability of
coinciding with one of those true exits.

During a residual piece the base stays fixed. Every actual auxiliary
start either has one successful return at the SAME base or terminates
the whole experiment at that same base. The residual Poisson compensator
identifies its successful-return base counting measure with a_bar/h.
Combining these statements gives the EXACT measure identity

    a_bar=n_bar-h kappa,
    m_bar=2 n_bar-h kappa.                           (V2)

In particular

    0<=h kappa<=n_bar,
    n_bar<=m_bar<=2 n_bar.                           (V3)

There is no base derivative error, weak-limit qualification, or hidden
occupation refitting in V2. The equality holds against arbitrary
nonnegative Borel base observables, first by counting and then by
monotone convergence. It is stronger than comparing total expected
durations. In particular

    E U_aux=E T_phys-h P(auxiliary exit).             (V4)

The terminal branch has not been discarded: its exact effect is the
explicit nonnegative measure h kappa. The same identities hold for
n_i,a_i,m_i,kappa_i of either initial population, with its immutable own
true-height record.

## 3. Full virtual residual occupation and its precise error measure

For a constant row a_I let P_s^I be its full translation-invariant
velocity semigroup and define the probability resolvent

    R_h^I=(1/h) int_0^infinity exp(-s/h)P_s^I ds.      (V5)

The base variables are held fixed in this operator. Let R_h^(I,killed)
be its corresponding subprobability resolvent, stopped at the actual
residual source/height/velocity guard, with no substitution of the
terminal receiver. Conditional on an actual auxiliary start, its
expected preterminal occupation is h R_h^(I,killed). V1 therefore gives

    a=sum_I (R_h^(I,killed))^* n_I.                  (V6)

Define the full VIRTUAL residual occupation

    a_tilde=sum_I (R_h^I)^* n_I.                    (V7)

This means that a residual piece is continued by its SAME constant Levy
row after a true exit until its already generated exponential observation.
It is only a comparison measure. It is not a continuation of the original
PDE experiment and supplies no source equation outside the legal box.

The difference e_h=a_tilde-a is a nonnegative measure. There is at most
one actual auxiliary exit. Conditional on that exit before the independent
exponential observation, memorylessness gives remaining mean duration h.
The base remains fixed throughout its virtual continuation. Consequently

    (e_h)_bar=h kappa,
    ||e_h||=h P(auxiliary exit).                    (V8)

This is an exact equality, not a bound by the maximum sampled interval.
Since every R_h^I preserves base mass, V7--V8 give another direct proof
of V2. The full phase law of e_h is left explicit; it is not replaced by
a density or a stopped contact value.

## 4. A uniform Gaussian minorant of every constant residual resolvent

There are structural constants c0>0 and tau0>0 such that, for every
constant even row eta0<=a(w)<=M and every h>0, its probability resolvent
has the global velocity-kernel minorant

    R_h^a(dz)>=c0 gamma_(tau0 h^(2/sigma))(z) dz.      (V9)

Here gamma_s is the centered d-dimensional Gaussian density of covariance
s I. Constants depend only on d,sigma,eta0,M. No regularity of a in its
mark variable is needed.

A direct proof avoids any rough-coefficient density theorem. Split the
constant Levy process as S+Z, where S is the isotropic eta0/2 stable
process and Z has the remaining even row bounded above by M. The stable
maximal estimate gives, for some fixed structural L,

    P(|Z_u|<=L u^(1/sigma))>=1/2.                    (V10)

The isotropic stable density satisfies a Gaussian-shaped lower bound

    p_S(u,z)>=c u^(-d/sigma)
                         exp[-C |z|^2/u^(2/sigma)]. (V11)

For completeness, represent S_u as a Brownian motion at an independent
positive sigma/2-stable time. Its Laplace transform is
`exp[-c u q^(sigma/2)]`, obtained from the positive stable Levy measure,
so its scale is u^(2/sigma). Choose a fixed compact interval (a,b) inside
(0,infinity) carrying positive mass for that positive finite time at u=1.
Restrict the Brownian mixture to the corresponding scaled interval.
The Gaussian normalizations and exponents on that interval give V11.
This uses only the constant isotropic reference.

Convolving V11 with Z on the event V10 and using
`(|z|+L u^(1/sigma))^2<=2|z|^2+2L^2 u^(2/sigma)` gives

    p_a(u,z)>=c' u^(-d/sigma)
                          exp[-C'|z|^2/u^(2/sigma)].

For u in [h,2h], this is a fixed positive multiple of a Gaussian with
covariance tau0 h^(2/sigma)I, after choosing tau0 small enough. Integrate
over that interval in V5. Its exponential weight has mass e^(-1)-e^(-2),
which proves V9 uniformly in the held row.

## 5. Actual-source domination for a velocity-observed physical carrier

Let J_h be convolution in v by the Gaussian in V9, leaving t,x exactly
unchanged. Uniformity in I and positivity of n_I give

    c0 J_h^*n <=sum_I(R_h^I)^*n_I=a+e_h.             (V12)

This is a measure inequality on the ORIGINAL full phase. In particular,
for any nonnegative Borel observable Phi supported in a fixed legal
source compact K and bounded there by B_K,

    int_K Phi d(J_h^*n)
       <=c0^(-1) int_K Phi da
                        +c0^(-1) B_K h P(auxiliary exit). (V13)

Every term in the first integral is the original observable at an actual
source-paid auxiliary state. The second is the explicit true-exit
continuation error; the virtual process is used only through its bounded
mass on K. No PDE source is assigned to its states outside K.

For IPB's original complete F, one may take on K

    Phi=P_F+N_F+|YF|+|L_kF|,

bounding a merely measurable row term by Lambda(P_F+N_F) when needed.
The actual auxiliary integral is paid by IPB. The corresponding fixed-
stage supremum is finite on K. Taking h small enough that h B_K tends
to zero yields a uniform ORIGINAL unscaled source/action budget under
this Gaussian velocity-observed physical measure.

For the native G=exp(-alpha F/2), take instead

    Phi=P_G+N_G+|YG|+|L_kG|+Gamma_k(G).

The continuous constant-row upper bounds for these original quantities
have finite fixed-stage suprema on K. IPB pays their actual auxiliary
integrals at order alpha. Since h is selected after the classical stage,
one may additionally require h B_K=o(alpha). Then V13 pays the full
original all-mark native action and energy under J_h^*n at the same
order, on K. All finitely many such extra mesh requirements are compatible
with IPB's already declared order.

The statement is about the ORIGINAL field evaluated on an observed
carrier. It does NOT assert that a mollified field satisfies the original
row equation, that an observed posterior equals that field, or that a
coefficient can be refitted after observation. The Gaussian width is
specifically sqrt(tau0) h^(1/sigma); no uniform fixed-width observer
follows from V12.

## 6. A localized actual anti-hyperplane inequality

There are further structural constants r0,p0>0 such that, for every
deterministic Borel unit field n0(t,x) and finite Borel offset b0(t,x),
putting r=r0 h^(1/sigma) gives

    int w(t,x) 1_(|n0(t,x).v-b0(t,x)|>r) dm
       >=p0 int w dn_bar-h int w d kappa             (V14)

for every nonnegative Borel base weight w for which the terms are
finite. In particular it holds for bounded weights. This is a local
base-measure comparison, not only a global lower bound.

To prove it, condition on any actual auxiliary start and its held row.
The base and hence n0,b0 are now fixed. The one-dimensional projection
of a constant full even row has characteristic exponent at least
c|xi|^sigma, uniformly in the unit direction. Fourier inversion therefore
bounds its density at time s by C s^(-1/sigma). On the event that its
fresh exponential duration lies in [h,2h], the probability of lying in
an interval of radius r is at most 2C r0. Choose r0 so this is at most
1/4. The full virtual endpoint consequently lies outside the prescribed
tube with probability at least

    p0=(3/4)(e^(-1)-e^(-2))>0,                      (V15)

or any smaller structural constant.

Sum these conditional virtual endpoint bounds over actual auxiliary
starts. Every failed auxiliary contributes at most its one base weight
to the difference between virtual and successful endpoint counts.
Physical Campbell gives h times the start weight as int w dn_bar.
Operational Campbell bounds h times the successful-return off-plane
weight by the actual whole-clock integral on the left of V14. This
proves V14 with the SINGLE actual auxiliary-exit measure kappa.
All conditioning precedes fresh residual noise and its exponential
duration. The plane field may be chosen from the deterministic law,
but not from a future sample trajectory.

For example, on any base set where

    h kappa <=(p0/2)n_bar,

the actual whole-clock mass outside every specified width-r affine
velocity hyperplane is at least (p0/2)n_bar on that set. The exceptional
set obtained by comparing these Radon--Nikodym derivatives has physical
base mass at most 2h P(auxiliary exit)/p0. This uses V3 to ensure the
derivatives exist. Multiplication by r^2 gives the corresponding lower
bound for the truncated normal second moment.

## 7. What these identities add, and what they do not add

V2 removes the generic uncertainty between physical and operational BASE
clocks for this balanced experiment. V12--V13 give actual-source payment
for one genuine velocity observer, with an explicit honest terminal
remainder. V14 is a matched-scale conditional-spread statement derived
from its mandatory full stable residual interval, rather than from a
postulated covariance of an arbitrary rough-row law.

These assertions do not transfer that spread to the physical velocity
disintegration at a fixed base. The auxiliary and physical full PHASE
measures may differ even though their base measures obey V2. Nor does a
lower spread at a width tending to zero exclude concentration on a
hyperplane in a weak limit. The native graph-width/mesh relation and the
spatial communication or signed-current estimate remain separate
mathematical obligations.

