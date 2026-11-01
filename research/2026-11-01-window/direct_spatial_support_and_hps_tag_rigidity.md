# Actual spatial support and a tag-rigidity consequence of HSG

Date: 2026-11-01. Author: `/root/direct_route`.
Status: support lemma and a proper-class consequence of
`direct_hps_allorders_spatial_gain.md` (HSG), independently audited
PASS in `carrier_packing_audit_spatial_support_tag.md`.
The support lemma is general; the density and tag conclusion use
HSG's extra tied superlacunary Fourier-support hypothesis.

## STR1. Full spatial support for the actual stable class

Let X'=V in one dimension and let V have no continuous martingale
part and the symmetric increment convention, with predictable
jump density between lambda nu(dw) and Lambda nu(dw), where
nu(dw)=|w|^(-1-sigma)dw, 0<sigma<2. The same statement below
holds with these bounds restricted to |w|<=W for a fixed W>0
and with no jumps outside that ball. The row may depend on the
entire past. For every t>0 and every nonempty open interval U,

    P(X_t in U)>0.                                  (STR1)

No density is claimed by this lemma.

First condition on an initial event of positive probability on
which (X_0,V_0) lies in a sufficiently small rectangle about some
(x_0,v_0). Such a rectangle exists for every initial phase
probability. Initial conditioning preserves the predictable
characteristic bounds. Fix y in U and tau_0 in (0,t). Choose
a finite integer n and a nonzero mark w_0, with |w_0|<W in
the bounded-jump version, such that

    n(t-tau_0)w_0=y-x_0-tv_0.

If the right side is zero, instead use n=0 and no prescribed
macro jumps. For a nonzero right side, choose n large enough to
make |w_0|<W/2 when necessary. Small fixed neighborhoods of
the prescribed time and mark ensure that any n such jumps
contribute a position displacement close enough to the displayed
one. The initial rectangle is chosen sufficiently small that
its free-flight error is likewise below the allocated tolerance.

Choose a deterministic finite even measure J(dw), supported in
small neighborhoods of +w_0 and -w_0 and with positive density
on those neighborhoods, such that J<=lambda nu. Its support is
inside the retained ball if there is a bounded-jump cutoff.
For n=0 any such fixed nonzero compact even channel can be used.
Choose epsilon>0 smaller than the distance of supp J from zero.

There is an explicit finite-jump change of law Q_epsilon under
which the actual compensator is unchanged on |w|<=epsilon and
is exactly J(dw)dt on |w|>epsilon. Namely, for the original
predictable macro density K_u(dw), retain the density fraction
g_u(w)=dJ/dK_u(w) on |w|>epsilon and use

    Z_T=exp(integral_0^T [K_u(|w|>epsilon)-J(all)]du)
                       product_(macro jumps u<=T) g_u(Delta V_u).

Here g=0 off supp J, and T=t. The removed macro rate is
uniformly bounded for fixed epsilon. Thus this counting-process
stochastic exponential is bounded above by exp(C_epsilon T),
is a true martingale, and has conditional mean one given the
initial sigma field. It defines Q_epsilon absolutely continuous
with respect to the original law. The standard compensator
product calculation proves the stated new characteristics.
Both the retained small-mark row and J are even, so the symmetric
drift remains zero; no unrecorded compensation drift is present.

The macro point measure under Q_epsilon has deterministic
compensator J(dw)dt, hence is the Poisson random measure with
that intensity, also conditionally on the initial sigma field.
For completeness this characterization follows by applying the
bounded exponential compensator formula to deterministic
nonnegative step functions of (time,mark); its Laplace functional
is exp(integral(e^(-f)-1)Jdw dt). No independence from the small
martingale is asserted or used.

The event E that there are exactly the n prescribed macro jumps
in their time/mark neighborhoods and no other macro jumps has
probability p_0>0 under Q_epsilon, independent of epsilon once
epsilon is below supp J. For n=0 it is the event of no macro
jumps. The remaining velocity component M^epsilon is a
square-integrable martingale with

    E_Q sup_(u<=t)|M_u^epsilon|^2
                      <=C Lambda t epsilon^(2-sigma).

Consequently its position contribution is bounded by
t sup|M^epsilon|. Choose epsilon small enough that the probability
this error exceeds the allowed tolerance is less than p_0/2.
Then the intersection of E with the small-error event has positive
Q_epsilon probability. On that intersection X_t belongs to U.
Since Q_epsilon is absolutely continuous with respect to the
original law, STR1 follows. The subtraction p_0-P(error) is
why no independence between macro and small jumps is needed.

## STR2. Smooth spatial laws preclude an initial immutable spatial bit

Suppose in addition that the law has a deterministic Borel
coefficient in HSG's tied superlacunary packet class. Let I be a
binary initial-measurable tag, with both probabilities positive,
such that conditioning on I preserves that same coefficient.
This last condition is automatic for the usual tagged initial
laws solving the same martingale problem; it excludes a silent
change to color-dependent rows.

There cannot exist a Borel chi(t,x) such that

    I=chi(t,X_t) for dt x P-almost every (t,omega)

on a nonempty positive-time strip. Indeed choose a deterministic
time t in that strip at which the equality holds for both colors.
For each conditional initial color law, HSG supplies a continuous
spatial density r_i(t,x), and STR1 gives full spatial support.
The positivity sets {r_i(t,.)>0} are therefore open and dense.
Their intersection is a nonempty open set, and on a smaller open
interval both densities have positive lower bounds.

On the other hand the readable-tag assertion forces the two
conditional spatial laws to be mutually singular, supported on
{chi(t,x)=0} and {chi(t,x)=1}. This contradicts their strictly
positive density overlap. The argument uses neither a phase
density nor a regularity assumption on chi.

The same conclusion holds for the fixed bounded-jump auxiliary
law by HSG7 and STR1. This is a genuine rigidity result for the
HSG coefficient class. It is not a proof that every general
measurable row has a smooth spatial density, nor does it assert
that every abstract monokinetic graph would itself reveal an
initial tag.
