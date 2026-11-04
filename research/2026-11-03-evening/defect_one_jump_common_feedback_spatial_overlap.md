# One large jump improves the finite-rate spatial communication component

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary communication estimate; independent audit requested.
Abbreviation: OJC.

For a common-feedback stable row that is a finite-rate perturbation of
a deterministic additive baseline, every spatial terminal readout has
an endpoint communication component of mass
`c(1+M)^(-(1+sigma))`. This holds in every dimension. In dimension one
the same estimate holds for full-phase readouts. It improves SOC's
two-large-jump exponent for these scopes, without paying the remaining
likelihood action or the positive core response in FCS.

## OJC1. A one-jump additive spatial component in every dimension

Write `q=1+sigma`, `nu(dw)=|w|^(-d-sigma)dw`. Consider any deterministic
even additive multiplier a_t(w) in a fixed interval `[l,u]`, with
`l>0`, on a short interval of length s. Start at any phase z=(x_0,v_0)
in the fixed compact box `|x_0|+|v_0|<=L`. Time translation of the
multiplier is permitted throughout.

There are constants `s_0,c>0` and a fixed spatial ball D, depending
only on the displayed parameters, such that for `0<s<=s_0`

\[
       \operatorname{Law}_z(X_s)(dx)\ge c s^q1_D(x)dx
              \quad\hbox{simultaneously for every such }z,a.
                                                        \tag{OJC1}
\]

Here the common submeasure is independent of both the initial phase
and the particular deterministic multiplier. No transition-density
regularity of a state-dependent row is being assumed.

Choose a large constant A compared with L+1 and split from the
additive row the INDEPENDENT constant channel

\[
        (l/2)1_{E_s}(w)\nu(dw),\qquad
        E_s=\{A_-/s\le |w|\le A_+/s\},              \tag{OJC2}
\]

where fixed positive A_- and A_+ are chosen below around the size A.
The remaining deterministic additive process has the same uniform
stable upper bound. Let its terminal velocity and position increments
be `(R_v,R_x)`. The stable maximal bound implies

\[
 P(|R_x|>1)\le P(\sup_{t\le s}|R_v(t)|>1/s)
                         \le C s^{1+\sigma}.           \tag{OJC3}
\]

For small fixed s_0 the event `|R_x|<=1` therefore has probability
at least 1/2, uniformly in the initial phase and additive row.
It is independent of the selected constant channel.

Require exactly one selected-channel jump on the whole interval, at
time `theta in [s/4,s/2]`. Conditional on the remainder,

\[
          X_s=x_0+s v_0+R_x+(s-\theta)w.              \tag{OJC4}
\]

Take D to be a fixed small ball around `A e_1`. For every x in D,
every allowed initial phase, every `|R_x|<=1` and every such theta,
the inverse mark

\[
             w=\frac{x-x_0-sv_0-R_x}{s-\theta}
\]

has norm between A_-/s and A_+/s after the fixed A_-,A_+ are chosen
widely enough. In particular its density under nu is bounded below
by `c s^(d+sigma)`. The Jacobian from w to x is
`(s-theta)^d`; its inverse is at least `c s^(-d)`.
The selected channel's total rate is `C s^sigma`, so the probability
of no additional selected jump contributes the survival factor
`exp(-C s^(1+sigma))`, bounded below. Integrating the time density
over `[s/4,s/2]` contributes a factor comparable with s. Thus the
conditional endpoint density on D is at least

\[
                  c s^{d+\sigma}s^{-d}s=c s^{1+\sigma}.

\]

Averaging the independent remainder event proves OJC1. The construction
uses the actual selected-channel Poisson law; it is not a heuristic
probability of hitting one prescribed mark.

## OJC2. Full phase needs only one selected jump in dimension one

If d=1, the jump time and mark are two continuous parameters and can
already generate a common density in the two-dimensional phase space.
There are explicit common submeasures eta_s on phase space with

\[
       \operatorname{Law}_z(X_s,V_s)\ge\eta_s,
                  \qquad\eta_s(\mathbb R^2)\ge c s^q,
                                                        \tag{OJC5}
\]

uniformly in the same initial phases and additive rows.

Use the same independent annular channel. This time retain the event
`sup_(t<=s)|R_v(t)|<=1/s`, so both `|R_v|<=1/s` and `|R_x|<=1` hold.
Its probability is at least 1/2 for small s. Put

\[
 a=x_0+s v_0+R_x,\quad b=v_0+R_v,
 \quad
 D_s=\{|x-A/2|<\varepsilon,\ |s v-A|<\varepsilon\},
                                                        \tag{OJC6}
\]

with fixed epsilon>0 and A large compared with L+1. The endpoint map
is

\[
                (\theta,w)\longmapsto
                  (a+(s-\theta)w,\ b+w).             \tag{OJC7}
\]

For each point in D_s its inverse is

\[
          w=v-b,\qquad
          \theta=s-\frac{x-a}{v-b}.                  \tag{OJC8}
\]

The fixed choice of A makes `w` positive of size A/s and puts theta
in `[s/4,3s/4]`, uniformly in the initial phase and retained remainder.
Enlarge the selected annulus once to contain all these marks. The
absolute determinant of OJC7 is `|w|`. Hence the exactly-one-jump
phase density is at least

\[
                    c s^{1+\sigma}s=c s^{2+\sigma}
                                  \quad\hbox{on }D_s.  \tag{OJC9}
\]

The area of D_s is `4 epsilon^2/s`. Averaging the independent
remainder event proves OJC5. This is the same legitimate one-jump
phase-map geometry used in AFC, now with a deterministic additive
remainder and a common compact initial set.

For d>1, one jump supplies only d+1 time/mark parameters for 2d phase
coordinates. OJC5 is therefore NOT asserted in higher dimension.
OJC1's spatial component is all that is used there.

## OJC3. Put the additive component at the end of the actual common law

Consider a common-feedback kinetic law with multiplier

\[
 k^c(t,z,w)=a_0(t,w)+b(t,z,w),\qquad
 0\le b\le B1_S,\qquad \nu(S)<\infty,               \tag{OJC10}
\]

where a_0 is deterministic and in `[l,u]`, and the complete row has
a fixed uniform stable upper bound. Its literal realization uses an
independent finite potential proposal clock of rate `M=B nu(S)`.
The perturbation set S can be unbounded. The original compact joint
initial law of `(I,Z_0)` is retained; the bit I is thereafter unused
by the common feedback. Let the terminal time range in
`[T_-,T_+]`, with `T_->0` fixed.

Uniform upper-stable maximal moments imply there is ONE compact phase
set K, independent of M, the common feedback and the binary tag, with

\[
          P(Z_{T-s}\in K\mid I=i)\ge3/4,
                       \qquad i=0,1,                 \tag{OJC11}
\]

for every sufficiently short deterministic s used below. For balanced
tags this follows directly from the common initial compact bound and
the conditional upper-stable moment estimate. More generally each tag
may have any prescribed positive probability with the constants
adjusted to its initial moment bound.

Choose a fixed `c_0<=min(s_0,T_-/2,1)`, with s_0 now the additive
component constant for K, and set

\[
                      s=\frac{c_0}{1+M}.             \tag{OJC12}
\]

Condition on the actual past at time `T-s`. On the event that there
are NO potential proposals during the final interval, the future is
exactly the deterministic additive baseline. That event has conditional
probability `exp(-Ms)>=exp(-c_0)` and is independent of the past and
the baseline increments. Thus OJC1 and OJC11 give, for EACH tag,

\[
 \operatorname{Law}(X_T\mid I=i)(dx)
                  \ge(3/4)e^{-c_0}c s^q1_D(x)dx.
                                                        \tag{OJC13}
\]

Consequently the two actual spatial endpoint laws have a common
component of mass at least

\[
                    c(1+M)^{-(1+\sigma)}.             \tag{OJC14}
\]

For d=1, OJC5 used in the same final interval gives the IDENTICAL
lower bound for their full-phase endpoint laws. The bit-conditioned
phase laws BEFORE the final interval need not overlap; both merely
put positive mass in the same fixed compact set, and the additive
component is common to every point of that set.

Placing the component in the LAST interval is essential to the
all-dimensional spatial claim. Overlap of spatial marginals alone
does not survive arbitrary subsequent dynamics, because their velocity
conditionals may differ. Here no dynamics occurs after the displayed
spatial component.

For balanced tags, every Borel spatial terminal readout F in [0,1]
therefore satisfies

\[
 \boxed{\quad E|F(X_T)-I|\ge c(1+M)^{-(1+\sigma)}.\quad}  \tag{OJC15}
\]

The same statement holds for every full-phase readout F(X_T,V_T)
when d=1. Constants absorb the factor 1/2 from the two balanced priors.

## OJC4. Consequences for the exact SOC and FCS gates

For SOC's actual small-only completion, `M_r<=C r^(-sigma)`. If
F=F(x) is the common smooth spatial terminal readout, denote its
original wrong-bit mean by e_old and its global spatial Hessian bound
by H_F. SOC's conditional centered small-noise coupling and CFB's
old-population likelihood action give

\[
 \boxed{\qquad
 e_{\rm old}+C H_F r^{2-\sigma}+C\sqrt{A_r}
                       \ge c r^{\sigma(1+\sigma)}.
 \qquad}                                                \tag{OJC16}
\]

This strengthens SOC's earlier two-jump polynomial lower bound for
its spatial readout in every dimension. A_r is still the EXACT
ambiguity-weighted squared row-contrast action on the completed law;
none of its occupation or conditioning is changed by OJC.

In dimension one, FCS's terminal clipped raw profile is also covered,
even though it depends on both x and v. Its alternative source gate
improves to

\[
                  b_\alpha+H_r\ge c r^{\sigma(1+\sigma)}.
                                                        \tag{OJC17}
\]

In higher dimensions, FCS retains its original full-phase exponent
unless its particular terminal profile has an additional spatial-only
representation. Likewise JMT gets the improved exponent whenever
its terminal common profile is spatial-only.

The available logarithmic original spatial-copy risk still does not
pay OJC16 by the crude `A_r<=C r^(-sigma) R_r` estimate. Nor does this
component control FCS's new-law positive core response. These remain
separate analytic obligations.

## OJC5. The short additive exponent is optimal in its stated generic scope

Start two actual upper-stable laws at `X_0=+e_1` and `X_0=-e_1`, with
V_0=0, and compare their spatial laws at a short time s. For either
law, crossing the separating hyperplane requires

\[
             \sup_{t\le s}|V_t|\ge1/s.
\]

The conditional stable maximal estimate bounds this probability by
`C s^(1+sigma)`. The half-space test therefore shows that the maximal
common mass of the two spatial endpoint laws is at most
`C s^(1+sigma)`. Taking both rows to be the same constant additive row
gives an example within OJC1. Thus its short-time exponent q cannot
be improved under only generic compact-start and stable-bound data.

This does NOT prove that the M-dependent lower bound in OJC14 is
optimal on a fixed macroscopic time interval. Later common dynamics
may communicate more efficiently than the one final quiet interval.
In particular it is not a counterexample to the desired uniform
Krylov--Safonov mechanism.

## Provenance and scope

SOC `defect_small_only_common_feedback_criterion.md`,
`c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`, provides the actual
small-only completion, finite-proposal interface, and earlier
two-jump full-phase component. CFB provides its exact likelihood
action. AFC `defect_common_feedback_action_budget_calibration.md`,
`e85ea67738e8a1b4ae55550677c0cb249216bdde`, supplies the independently
audited one-jump phase-map precedent. Root's OJD proves a different
one-jump SPATIAL OCCUPATION lower bound for an actual general row;
OJC concerns additive endpoint common submeasures and a final quiet
interval of a finite-proposal common-feedback law.

FCS `defect_finite_core_sign_control_source_gate.md`,
`2a9c626655b5929c81a4107d760de85779d94f20`, and JMT use the improved
component only in the scopes stated above. No new normalized rough
profile source estimate, common-law fidelity transfer, or resolution
of the unrestricted target is claimed.
