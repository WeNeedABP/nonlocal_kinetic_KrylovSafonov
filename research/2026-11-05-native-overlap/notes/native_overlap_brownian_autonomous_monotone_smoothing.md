# Brownian time integration smooths an autonomous scalar monotone graph

Date: 2026-11-05. Author: /root/native_overlap. Abbreviation: BMS.
Status: proved proper-class lemma and a precise scope distinction.
This does not settle OPEN-1 or the original target.

## 1. Why this is a separate test

NSE, \`research/2026-11-04-window/core_native_brownian_center_envelope_law.md\`
(blob \`15ac751466206b6d6582058b09d1e3eaa28de537\`), constructs genuine
selected laws with Brownian center C and physical transport equal to a
quadratic-envelope winner. Its graph is monotone in C at each fixed
(t,x). Its source and receiving-curvature ledger is stronger than
monotonicity and an L2 displacement bound.

PSM, \`research/2026-11-04-window/core_pure_singular_native_contact_population.md\`
(blob \`f7bed5bd208df52216b5391e75ed41e04fd1379d\`), constructs an
everywhere finite bounded C^{1,theta} potential with uniformly finite
full stable curvature and a strictly increasing singular proximal
map. A population indexed by a FROZEN center has purely singular
spacetime occupation. PSM therefore rules out an occupation-density
criterion based only on finite receiving fibers and stable curvature
for that frozen-center population.

It does not treat the time-varying Brownian center in NSE. The result
below proves that PSM's autonomous singular map cannot retain this
pure singularity after Brownian time integration.

HQC, \`research/2026-11-04-window/challenge_horizontal_flux_quantization_counterexample.md\`
(blob \`a39af40760823deb81aa0d9886d1a556b21263e0\`), does have a Brownian
observed velocity and countable spatial carriers. Its actual transport
is a predictable conditional-mean slope held between grid times. It
does not identify that slope as an instantaneous proximal selection
of one finite profile, nor realize the native source/receiving
identity. The argument below does not apply to HQC, whose transport
depends on past quantization rather than one autonomous function of
the current center.

## 2. Autonomous scalar theorem

Let g:R->R be locally bounded, right-continuous, and strictly
increasing, with

    lim_(c->+infinity) g(c)=+infinity,
    lim_(c->-infinity) g(c)=-infinity.                     (BMS1)

No absolute continuity, derivative lower bound, or Lipschitz
regularity is assumed for g. Its Stieltjes measure dg may be purely
singular. Let B be a standard scalar Brownian motion and let T>0.
For arbitrary deterministic x,c_0 define

    X_T=x+integral_0^T g(c_0+B_s) ds.                     (BMS2)

Then

    Law(X_T) is equivalent to Lebesgue measure on R.      (BMS3)

In particular its density is positive almost everywhere. Any two
such laws, with possibly different g,x,c_0, have a nonzero common
absolutely continuous component. This is qualitative: no lower bound
uniform over a family of g is claimed.

Replacing B by a fixed positive multiple of B changes none of these
conclusions. Applying BMS3 at every T>0 and using Fubini also shows
that the time-position occupation measure on any nonempty finite
positive-time interval is equivalent to dt dx.

## 3. One independent Gaussian coordinate

Fix a in (0,T), and put

    h_s=min(s/a,1),  Z=B_a,  R_s=B_s-h_s Z.               (BMS4)

Cov(R_s,Z)=min(s,a)-a h_s=0. Joint Gaussianity therefore makes Z,
which has the N(0,a) density, independent of the entire residual
path R. The restriction of R to [0,a] is a Brownian bridge from zero
to zero; after a, it is an independent Brownian motion starting at
zero.

In its own filtration, R is a continuous semimartingale with
quadratic variation ds. On [0,a), it solves

    dR_s=dW_s-R_s/(a-s) ds.

The drift has finite total variation up to a almost surely, since

    E integral_0^a |R_s|/(a-s) ds
      <= C integral_0^a sqrt(s)/(sqrt(a)*sqrt(a-s)) ds
      < infinity.

It can thus be concatenated with the independent Brownian motion
after a without a quadratic-variation or finite-variation defect.

Conditional on R, BMS2 is the increasing transformation A_R(Z), where

    A_R(z)=x+integral_0^T g(c_0+R_s+h_s z) ds.             (BMS5)

The integral is finite on every bounded z interval because R is
continuous and g is locally bounded.

## 4. The conditional transformation is locally absolutely continuous

Write mu=dg, a positive Radon measure. For fixed y and s>0 set

    Y_s^y=(y-c_0-R_s)/h_s.

For each epsilon>0, Y^y on [epsilon,T] is a continuous
semimartingale with

    d[Y^y]_s=h_s^(-2) ds.

The semimartingale occupation-density formula therefore implies

    integral_epsilon^T 1_(Y_s^y in N) ds=0               (BMS6)

for every Lebesgue-null Borel set N, simultaneously for all such N
outside one exceptional event depending on y. Indeed multiply the
occupation measure with respect to d[Y^y] by the bounded continuous
weight h_s^2. Taking a countable union over epsilon decreasing to
zero shows that the occupation measure
\`N -> integral_0^T 1_(Y_s^y in N) ds\` is absolutely continuous.

This assertion holds almost surely for every fixed y. Using Fubini
against mu on each bounded y interval, outside one residual-path
null event it holds for mu-almost every y. The measurable-kernel
version of the occupation formula can be used throughout. Mixtures
of these absolutely continuous measures are absolutely continuous.

For u<v, Tonelli and the Stieltjes representation of g give

    A_R(v)-A_R(u)
      =integral mu(dy) integral_0^T
             1_(u<Y_s^y<=v) ds.                          (BMS7)

When u,v range over a fixed compact set, the integrand is supported
in a bounded y interval depending only on that set and sup|R|.
Localization to integer bounds on sup|R| avoids any random-measure
ambiguity. Formula BMS7 and BMS6 prove that the Stieltjes derivative
dA_R is absolutely continuous on every compact interval, almost
surely. Hence A_R is locally absolutely continuous.

This step is more than an averaged derivative calculation.
Absolute continuity of the expectation of a random measure alone
would not imply pathwise absolute continuity. Here each fixed-y
occupation kernel is itself absolutely continuous before mixing
against dg.

## 5. Strict positivity of the derivative

The tail part

    F_R(z)=integral_a^T g(c_0+R_s+z) ds

has a continuous derivative obtained by convolution with the
Brownian local time L of the residual Brownian path after a:

    F_R'(z)=integral L_(T-a)^(y-c_0-z) mu(dy).            (BMS8)

The local time is continuous and compactly supported in its level
variable. Convolution against a locally finite measure consequently
has the asserted continuous derivative on every compact z interval.

Almost surely L_(T-a)^0>0. For example, Levy's identity gives the
same one-time law as the running maximum, which is strictly
positive at every deterministic positive time. By continuity, for
this residual path there exist delta>0 and kappa>0 such that

    L_(T-a)^q>=kappa  for |q|<delta.

Strict increase of g is precisely the condition that mu charges
every nonempty interval. Thus, for every real z,

    F_R'(z)
      >=kappa mu((c_0+z-delta,c_0+z+delta))>0.            (BMS9)

The prefix part of A_R is nondecreasing in z. Both parts are locally
absolutely continuous by Section 4, so

    0<A_R'(z)<infinity for Lebesgue-a.e. z.               (BMS10)

Moreover A_R is strictly increasing, and BMS1 plus h=1 on [a,T]
show that A_R(z) tends to the appropriate infinity as z tends to
either infinity. It is therefore an increasing locally absolutely
continuous homeomorphism of R onto R.

## 6. Equivalence of the conditional and unconditional laws

An increasing locally absolutely continuous homeomorphism A with
A'>0 almost everywhere takes null sets to null sets and has an
absolutely continuous inverse. One direct verification of the latter
uses the change-of-variables formula: if N is null, then

    integral_(A^(-1)(N)) A'(z) dz=|N|=0,

and positivity of A' makes A^(-1)(N) null. Conversely, if a Borel
set E has positive measure, its inverse image cannot be null,
because A itself takes null sets to null sets.

The Gaussian density of Z is everywhere positive. For almost every
R the pushforward by A_R is consequently equivalent to Lebesgue
measure. Averaging these conditional probabilities proves BMS3.
For two such laws with densities p_0,p_1 positive almost everywhere,
\`min(p_0,p_1) dx\` is a nonzero common component.

This proves the theorem without applying an ordinary kinetic
diffusion estimate to the false equation X'=C.

## 7. A stable-curvature criterion excluding flat proximal intervals

Here the stable order is sigma in [1,2). Let psi:R->[0,infinity]
be lower semicontinuous and finite almost everywhere. Fix b>0.
Every objective

    psi(v)+b(v-c)^2

attains a minimum, since it is lower semicontinuous, coercive, and
finite somewhere. Its minimizers form a monotone graph in c.
Take any monotone selection g; countably many center ambiguities
may be resolved right-continuously without changing Brownian-time
integrals.

Suppose one velocity v_0 minimizes at both centers c_-<c_+, and set
ell=c_+-c_->0. The two minimizing inequalities, evaluated at v_0+q
and v_0-q, give for q>0

    psi(v_0+q)+psi(v_0-q)-2psi(v_0)
                    >=2b ell q-2b q^2.                  (BMS11)

Thus every finite receiving radius r>0 has

    integral_(0<|q|<r)
        [psi(v_0+q)+psi(v_0-q)-2psi(v_0)+2b q^2]
        |q|^(-1-sigma) dq
      =infinity.                                        (BMS12)

The expression inside the integral is nonnegative at any quadratic
minimum, and BMS11 gives a positive multiple of |q| for small |q|.
The divergence is exactly at sigma>=1. No positive far-tail passage
or full-radius estimate is used.

Consequently an autonomous monotone proximal selection having finite
expected finite-radius receiving-gap budget along C_t=c_0+B_t on a
positive time interval cannot be constant on any nonempty center
interval. Brownian C_t has a strictly positive density at every
positive time, so such an interval would give an infinite budget
on a set of positive time-center measure. The selection is strictly
increasing.

Its limits at plus and minus infinity are plus and minus infinity.
For example, if arbitrarily large centers had minimizers v<=M,
choose a finite-profile point w>M. The lower bound psi>=0 and the
comparison with w imply a contradiction as c tends to infinity:
the quadratic cost difference grows linearly in c. The analogous
argument applies at minus infinity. More explicitly one first
confines v below as well, or uses
\`(v-c)^2>=(M-c)^2\` for all v<=M<c. Since psi(w) is finite, this
comparison is uniform over all such v.

BMS3 therefore applies. In this autonomous scalar class, finite
receiving curvature at stable order at least one enforces exactly
the strict graph property that Brownian time integration needs.

For sigma<1, a genuine corner has finite local stable curvature and
can produce a flat center interval. Section 7 makes no claim there.
The strictly increasing theorem in Section 2 is valid regardless
of sigma and covers PSM's singular homeomorphism.

## 8. Exact unresolved extension

The native NSE graph is g(t,x,c), possibly multivalued, and the path
solves X'=g(t,X,C) in the selected sense. Under the Gaussian
coordinate decomposition, changing z changes the whole X path and
therefore changes the profile used to choose the velocity. The
conditional transformation in BMS5 is then unavailable: it is not
an integral of one fixed monotone g evaluated at R+h z.

Pointwise monotonicity in c at fixed (t,x) does not control this
feedback. No passage from Sections 2 or 7 to a rough x-dependent
native graph is proved here. Nor is equivalence of every smooth
prelimit law a substitute for a uniform overlap estimate: its
common mass can tend to zero along a sequence.

The useful narrowing is therefore:

* PSM's full-fiber singular proximal mechanism survives frozen
  centers but is destroyed by Brownian time integration in its
  autonomous scalar form.
* HQC's predictable carrier code does not supply the instantaneous
  finite-profile/native-source completion needed to refute this
  more structured Brownian mechanism.
* A closing result must control x-dependent feedback using the
  native source and off-contact receiving structure, or establish
  a limit-stable overlap bound directly for the selected laws.

## 9. External source check

The only external inputs are standard Brownian and continuous
semimartingale local-time facts. The Brownian statements were checked
on 2026-11-05 against Jim Pitman and Marc Yor, *A guide to Brownian
motion and related stochastic processes*, author-hosted PDF:
https://www.stat.berkeley.edu/~aldous/205B/pitman_yor_guide_bm.pdf

Relevant locations: Section 3.4 for independent bridge/endpoint
decomposition; Section 5.6.2 for the bridge semimartingale equation;
Section 6.2, formula (74), for continuous local time and occupation
density; Section 6.2.1, formula (78), for Levy's local-time identity.
The semimartingale occupation formula used in Section 4 is its
standard quadratic-variation version, displayed there with the
actual quadratic variation of Y^y. The strict-increase smoothing
argument and its curvature application are proved above.

