# The singular terminal construction still has one common comparable endpoint law

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: direct companion calculation to STC, conditional on its audited
actual construction. It concerns the unconditioned circle endpoint,
not TGI's retained-clock hidden-innovation experiment.

## CST1. Retain the initial additive waiting interval

In `lower_activity_stable_singular_terminal_construction.md`, the
coefficient is exactly one until operational time t0=U-S, where
S=sum Delta_n<U/2. Let P_t be the standard stable circle semigroup
with Fourier multiplier exp(-t|m|^sigma), and let R be the actual
Markov transition from t0 through the stage accumulation at U.

R is legitimate here because the STC construction is pathwise unique
on every finite stage and its bounded stochastic integral converges
at U. Successive finite-stage solution maps are measurable in the
initial point and driving noise; taking their limit, with an arbitrary
default on its null failure event, supplies a measurable terminal
kernel. Independent future noise gives the Markov composition.
No phase-only Markov selection for a different rough limiting law
is being asserted.

The circle endpoint kernel from initial y is therefore

    K(y,dz)=integral P_(t0)(y,dw) R(w,dz).             (CST1)

Let pi be normalized circle Lebesgue measure. The actual singular
terminal measure in STC is mu=pi R, because pi P_(t0)=pi.

## CST2. The initial heat kernel is bounded above and below

For any t>0, the Fourier series

    p_t(y)=sum_(m in Z) exp(-t|m|^sigma) exp(i m y)

is absolutely convergent and is the density of P_t relative to pi.
Thus p_t<=sum_m exp(-t|m|^sigma). It has a structural positive
lower bound for t bounded away from zero. An elementary proof
uses the periodized stable Lévy kernel: it dominates kappa pi for
some kappa>0. Split off that independent finite uniform-jump channel.
If at least one such jump occurs, the endpoint is uniform, because
all remaining additive increments preserve Haar measure. Hence

    p_t>=(1-exp(-kappa t)).

Since t0>=U/2, there are 0<c_U<=C_U<infinity independent of all
Riesz frequencies and stage coefficients such that

    c_U pi<=P_(t0)(y,.)<=C_U pi for EVERY initial y.   (CST2)

Applying the same positive future kernel R preserves these inequalities:

    c_U mu<=K(y,.)<=C_U mu for EVERY initial y.        (CST3)

STC also has c_* mu_R<=mu<=C_* mu_R. Thus every initial circle
point has a singular terminal law, and all these laws are mutually
comparable to the SAME Riesz-product reference. Singularity does
not produce mutually singular input-label fibers in this example.

## CST3. Backward smoothing and an input-label information bound

For a bounded periodic terminal test phi, set h=R phi. Positivity
gives ||h||_infinity<=||phi||_infinity. By CST1,

    K phi=P_(t0)h.

Fourier differentiation therefore gives, for each integer l>=0,

    ||partial_y^l K phi||_infinity
       <=||phi||_infinity sum_m |m|^l exp(-(U/2)|m|^sigma),

with the obvious constant-mode convention for l=0. The backward
initial-state dependence is smooth despite singular forward
terminal measures. Under the kinetic focal lift the incoming
coordinate is y=x+Tv, so the same statement holds for periodic
terminal tests of X_T as a function of the incoming phase.

If an arbitrary random input label B only changes the initial circle
state, while all future randomness is averaged normally, each
conditional output law and its mixture obey CST3. Consequently

    I(B;Y_U mod 2pi)<=log(C_U/c_U).                  (CST4)

Indeed the conditional density relative to the mixture is at most
C_U/c_U, and the conditional KL is bounded by its logarithm.
This statement does not cover conditioning on a future clock or
inserting the hidden innovation after the initial waiting interval.
Those are precisely different channels in TGI.

## CST4. Scope of the diagnostic

The example disproves a universal fixed-terminal density inference,
even for a common Borel state field with stable lower and upper
bounds. It does not refute a backward Hölder estimate, and it does
not by itself violate source-retaining information bounds. CST3--4
show concretely why those conclusions cannot be inferred merely
from its singular terminal support.

Randomizing the single focal terminal time does not turn the example
into a positive-time occupation carrier: each realization still
singles out a time set of dt measure zero. Also the simple transform
Y=X+g(t)V cancels its continuous transport drift only when g'=-1;
such a g cannot vanish on a positive-measure set of times. A
spacetime singular construction requires a different chronological
mechanism, rather than a formal repetition of the same focus.
