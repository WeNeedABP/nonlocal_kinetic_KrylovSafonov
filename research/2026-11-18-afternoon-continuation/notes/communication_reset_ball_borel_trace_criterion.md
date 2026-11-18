# RCU30 — A genuine reset-ball Borel trace criterion

Date: 2026-11-18. Author: `/root/communication`.
**Proved conditional trace theorem and exact native bounds; the compression
premise below is not proved for the unrestricted research law.**

This addresses the actual CWG/NRS graph reduction, not a weak free-flight
limit. Its source inputs are CWG27 v2
`365eddd66c37b4ff1eb362b1ef2024ded4e13b89` and NRS27
`583ed9a90d7b500a2c45f8335e213ff59512fdad`: one genuine ordinary law,
continuous position, a finite constant-intensity absolute-velocity reset
channel, and its exact product Palm receiving measure. No new law is
substituted after a reset. RGL/SGB changes are unnecessary for this lemma.

The useful positive fact is that normalized descendants of **one** reset
velocity ball would suffice to transfer every bounded Borel field to its
actual birth trace, provided their densities are uniformly integrable
relative to the original projected occupation. This then rules out any
nonzero ordinary-time affine velocity annihilator. The last sections
quantify precisely what the Poisson clock and the existing label-width
budget do, and do not, supply toward that premise.

## 1. Same-law records and the actual descendant measure

Let `(X_t,V_t)` be an actual càdlàg kinetic law on a finite interval,
with X continuous and `X_t-X_s=integral_s^t V_r dr`. Assume a marked
subchannel of the original jumps has predictable compensator

`a_* eta(dv')dt`,                                      (1)

in absolute receiving velocity, with `a_*>0` constant and eta a
probability having a strictly positive Lebesgue density on an open
velocity ball. In NRS, (1) is the actual flagged reset channel; its
future retains the complete original residual law. The reset count
is finite on bounded intervals. Immutable original labels may be
retained throughout.

Fix a source-time interval `J=[a,b]` and a positive future buffer h0.
All paths are available through `b+h0`. Write

`rho(E)=E integral_a^(b+h0) 1_E(t,X_t)dt`,
`rho_J(E)=E integral_J 1_E(t,X_t)dt`.

Choose bounded open balls `C0` and `C` with the closure of C0 contained
in C, with eta having a strictly positive Lebesgue density throughout
C0 (take C0 inside the ball in the hypothesis). In particular
`eta(C0)>0`. At each ORIGINAL flagged reset T in J with
`V_T in C0`, let

`sigma_T=inf{s>0: V_(T+s) not in C}`.

Right continuity gives `sigma_T>0` almost surely for each selected
record. This is only an observation of a segment of the same path;
all later marks, including the true exit from C, are retained.

For `0<h<=h0`, define the projected descendant occupation

`nu_h(E)=E sum_(flagged T in J) 1_(V_T in C0)
                integral_0^(h wedge sigma_T)
                   1_E(T+s,X_(T+s))ds`,                 (2)

and set `Q_h=nu_h/h`.

There is an exact same-law density formula. Let

`N_h^C(t)=sum_(flagged T in J)
  1_(T<t<=T+h) 1_(V_T in C0) 1_(t-T<sigma_T)`.

Changing an endpoint convention at finitely many times does not affect
ordinary occupation. Fubini on the ORIGINAL paths gives

`nu_h(E)=E integral_a^(b+h0)1_E(t,X_t)N_h^C(t)dt`.

Thus `nu_h<<rho`, and the normalized density is

`f_h(t,x)=E[N_h^C(t)/h | t,X_t=x]`.                       (3)

This conditional expectation is with respect to the original time-path
occupation measure. No future gate is inserted into the compensator.

## 2. Exact weak birth limit

For every bounded continuous test F on time-position space,

`integral F dQ_h -> a_* eta(C0) integral_J F drho_J`       (4)

as h decreases to zero. Indeed, for each selected reset record,

`h^(-1) integral_0^(h wedge sigma_T)
                    F(T+s,X_(T+s))ds -> F(T,X_T)`.

Its absolute value is at most `||F||_infinity`. The original reset
count on J has finite expectation, so dominated convergence applies
to the sum. Only after removing the future gate in this limit is the
actual product Palm identity used:

`E sum_(T in J)1_(V_T in C0)F(T,X_T)
 =a_*eta(C0) E integral_J F(t,X_t)dt`.

The time coordinate and the source X are predictable at these original
marks. The proof retains the physical birth times and the true fresh
receiving velocities. It does not infer a Borel limit from (4).

The path segments in (2) are actual Lipschitz curves
`s -> (T+s,X_(T+s))`, with tangent `(1,V_(T+s))` in the bounded
velocity cone C. Consequently (2) is also an explicit cone-curve
representation of nu_h. This geometric fact alone does not transfer
the representation to the weak limit (4).

## 3. A sufficient compression premise and the Borel trace theorem

Assume the normalized densities in (3) are uniformly integrable
relative to rho as h decreases to zero. A precise sufficient form is

`lim_(K->infinity) limsup_(h->0)
          integral_(f_h>K) f_h drho =0`.                 (UI)

A sequence `h_n->0` with this property is enough. Equivalently, after
discarding a finite initial part of that sequence, the measures Q_h
are uniformly absolutely continuous with respect to the one finite
reference rho.

Then EVERY bounded Borel scalar or finite-dimensional vector field F
has the actual mean birth trace

`lim_(h->0) h^(-1) E sum_(T in J)1_(V_T in C0)
  integral_0^(h wedge sigma_T)
       |F(T+s,X_(T+s))-F(T,X_T)| ds =0`.                 (5)

**Proof.** Approximate F, by Lusin and a bounded continuous extension,
by a bounded continuous phi that agrees with F outside a Borel set
of arbitrarily small rho measure. The extension may have the same
fixed uniform bound up to an immaterial factor.

The receiving error in (5) is
`integral |F-phi|dQ_h`, uniformly small by (UI). The birth error is at
most

`E sum_(T in J)1_(V_T in C0)|F-phi|(T,X_T)
 =a_*eta(C0) integral_J |F-phi|drho_J`,

which is small because `rho_J<=rho`. This uses only a predictable
birth observable in compensation. The remaining continuous-field
error tends to zero by path continuity and dominated convergence over
the finite expected number of actual resets. First take h to zero,
then the Lusin exceptional mass to zero. This proves (5).

In particular, (UI) upgrades (4) to convergence against every bounded
Borel test. More importantly, (5) compares the field on each SAME
actual descendant to its own actual birth value; it is not merely a
marginal convergence statement.

## 4. One reset ball excludes every nonzero affine velocity annihilator

Let `n(t,x)=(n_0(t,x),n_x(t,x))` be a bounded Borel covector field
such that

`n_0(t,X_t)+n_x(t,X_t) dot V_t=0` for `dt dP`-almost every
ordinary time in the buffered interval.                        (6)

If (UI) holds for the one ball C0 above, then

`n=0` for `rho_J`-almost every `(t,x)`.                         (7)

To prove this, the original ordinary identity (6), multiplied by the
finite actual counting weight, remains zero on every segment in (2).
Use (5) for n to replace its future value by its birth value.
Right continuity of V at T also gives

`h^(-1) E sum_(T in J)1_(V_T in C0)
  integral_0^(h wedge sigma_T)|V_(T+s)-V_T|ds ->0`.

This last convergence is dominated: both pre-exit velocities and
the fresh initial velocities lie in one bounded ball. It uses the
true post-mark value V_T and the unchanged future path.
It follows that

`E sum_(T in J)1_(V_T in C0)
       |n_0(T,X_T)+n_x(T,X_T) dot V_T|=0`.

The product Palm identity converts this into

`a_* integral_J drho_J(t,x)
   integral_C0 |n_0(t,x)+n_x(t,x) dot v| eta(dv)=0`.       (8)

An affine function vanishing almost everywhere on an open velocity
ball with positive Lebesgue density has every coefficient zero.
Equation (7) follows.

This supplies an exact sufficient native trace input for the saved
PSH/RMG singular-normal reduction. It does not by itself prove (UI),
spatial density, or two-color communication for the unrestricted law.
The field-specific instance of (5) for the actual normal field would
already suffice and may be weaker than uniform integrability for all
Borel tests.

## 5. What the actual Poisson clock supplies

The count in (3) is bounded by the total original flagged reset count
in `(t-h,t]`. That count has Poisson parameter `a_*h` (or the same
upper moment bounds suffice). Conditional Jensen therefore gives,
for every fixed p>1 and `0<h<=min(h0,1)`,

`integral f_h^p drho <= C_p h^(1-p)`,

and

`integral f_h log_+ f_h drho <= C[1+log(1/h)]`.           (9)

Constants include the fixed buffered interval and reset rate. For
example, the first bound follows from
`E N^p<=C_p(h+h^p)`. For the second use convexity of `x log_+x`,
`E N=a_*h`, and `E[N log N]<=C h` for these Poisson variables.
The future quiet restriction only decreases the count and does not
permit a better conditional independence assertion.

These are real original-law bounds, but neither is uniform enough
to imply (UI). The unnormalized density of nu_h is dominated by the
conditional total reset count; dividing by h creates the exact loss.

## 6. The available numeric bounds and label-width budget do not imply UI

Here is a finite probability diagnostic, not a kinetic counterexample.
Let h_n=1/n, `p_n=1-exp(-a_*h_n)`, and let E_n be the union of n
equal tiny intervals, one at the left of each interval of length 1/n
in `[0,1]`, each having length p_n/n. Thus `|E_n|=p_n` and their
normalized indicators converge weakly to Lebesgue measure.

Take X uniform on `[0,1]`. Conditional on `X not in E_n`, put N_n=0.
Conditional on `X in E_n`, give N_n the Poisson distribution of mean
`a_*h_n` conditioned to be positive. Its unconditional distribution
is EXACTLY Poisson of mean `a_*h_n`, and

`E[N_n/h_n | X]= (a_*/p_n)1_(E_n)=:F_n`.

The measures `F_n dx` converge weakly to `a_* dx`. Their p moments
are of order `h_n^(1-p)` and their entropy of order `log(1/h_n)`,
exactly matching (9). Nevertheless their mass a_* is entirely on
sets of measure p_n tending to zero, so they are not uniformly
integrable.

Adding the immutable label `I=1_(X>1/2)` does not change this example.
For any of CWG's fixed Student observation noises with a positive
fractional moment beta<1, thresholding the noisy position gives

`Brier(epsilon) <= C epsilon^beta`.

Indeed an erroneous threshold requires
`|X-1/2|<=epsilon |Z|`, and
`E min(1,2epsilon|Z|)<=C epsilon^beta`. The entire logarithmic-width
Brier integral is therefore finite while the conditional-count
densities still fail UI. This disproves an inference from only that
label-width budget and the Poisson marginal moment bounds to (UI).
It does not realize a compatible family of actual reset paths or
refute a theorem exploiting their full stable time evolution.

## 7. Concrete remaining action

For the actual native graph law, prove (5) for its PSH normal field,
or establish (UI) for one genuine bounded reset ball. A valid proof
must use additional information from the actual original evolution
or native field beyond the two numeric controls in Section 6.
Compensating a future quiet event as if it were a predictable birth
weight, or passing a Borel field through weak free-flight convergence,
would not establish this input.
