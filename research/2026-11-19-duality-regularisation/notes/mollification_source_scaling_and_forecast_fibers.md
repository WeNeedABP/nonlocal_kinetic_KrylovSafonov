# Kinetic mollification source scales and a forecast-fiber envelope

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: direct auxiliary derivations and scope checks; independent audit pending.
The unrestricted target remains open. No same-history estimate for SHF32 is
claimed below.

## 1. Exact inherited inputs and what was checked

The complete following sources were read at main
`e06c2ac8a80f0848d37235abcea25d49100bca60`:

- SCM32, `../../2026-11-19-morning-continuation/notes/alternative_semiconcave_uniform_mollification_source.md`,
  blob `b4c68977385d1d6a635f03053c869feba41cf9d7`, and its matching
  `root_audit_semiconcave_uniform_mollification_source.md`.
- SHF32, `../../2026-11-19-morning-continuation/notes/native_single_hinge_first_exit_forecast_source.md`,
  blob `e2c12a59e6c07b3407c1b06bbd38066a7c866f74`.
- SFS32, `../../2026-11-19-morning-continuation/notes/alternative_separate_forecast_first_exit_source.md`,
  blob `504fa52392d61ce52a0a3d96ffe4b67ec7a01015`.
- RWO32, `../../2026-11-19-morning-continuation/notes/receiving_two_reset_width_optimized_source_margin.md`,
  blob `2690a16b0a29e95b0edc4a8928441a64d3ffb101`.
- SSD32, `../../2026-11-19-morning-continuation/notes/native_selector_source_cost_duality.md`,
  blob `010a56aa1695bc9784d20d47b721096bec866468`.
- ACI30, `../../2026-11-18-afternoon-continuation/notes/forecast_angular_contact_envelope_source_interface.md`,
  blob `24e659d24516e5728b6b85f8c781940508091718`.

The pointwise SCM32 Jensen bound and its radial integral were reconstructed.
This note does not re-audit the complete RWO/NDF law-construction dependencies.

Write `sigma=2s in (0,2)` and `nu(dw)=|w|^(-d-sigma)dw`. A generator is
`L_q f=(1/2) integral delta_w^2 f q(w)nu(dw)`; hence its Fourier symbol
for a constant row is nonpositive. In the probabilistic time orientation
used by the native source notes, the drift of a test is `b_q=T+L_q`.

## 2. Mollification errors alone can beat every prescribed power

SCM32 supplies, on its own actual stopped law,

    y(t)+E integral_0^(t wedge tau) averaged(Res) dr
      <= y(0)+(A+C epsilon)t
         +K eta^beta integral_0^t (y(r)+eta^2)^theta dr,       (M1)

where

    beta=min(sigma,1-sigma/2)>0,
    theta=(2-sigma-beta)/2 in (0,1),
    K=C_(d,sigma) r_ext sup_t A_Q(t)^(sigma/2),
    A_Q(t)=b+(t-T_*)^2/(2delta).

At a genuine zero anchor, `y(0)<=eta^2`. Put
`a=A+C epsilon`, `z0=y(0)+eta^2`, and `q=1/(1-theta)>1`.
The comparison in SCM32 gives

    y(t)+eta^2 <= [ (z0+aT)^(1-theta)
                         +(1-theta)K eta^beta T ]^q,
                                                     0<=t<=T. (M2)

Since `(u+v)^q<=2^(q-1)(u^q+v^q)`, it follows in particular that

    sup_(t<=T) y(t)
       <= C_theta [ eta^2+aT+(K eta^beta T)^q ].          (M3)

The corresponding complete upper certificate for the averaged residue is

    eta^2+aT
      +C_theta K eta^beta T
        [eta^2+aT+(K eta^beta T)^q]^theta.               (M4)

These estimates do not depend on the original classical Hessian. They
do depend on the declared envelope metric through K.

For a fixed T>0 and finite K, choose eta and epsilon after T. Every term
in (M3)--(M4) containing eta or epsilon tends to zero. Thus they can be
made smaller than any preassigned positive multiple of `T^P`, including
RWO32's `P=3+2sigma+min(d,sigma)`. This is a legitimate fixed-T statement,
and is stronger than an unspecified Lp approximation error.

Here is an explicit moving-T version. Suppose `K(T)<=C T^(-kappa sigma/2)`
for some fixed `kappa>=0`, and `A(T)<=C T^a` for `a>=0`. Set
`eta=T^r`, `epsilon=o(T^(P-1))`. A sufficient set of inequalities for
every term in (M3) to be `o(T^P)` is

    2r>P,
    a+1>P,
    [1+r beta-kappa sigma/2]/(1-theta)>P.               (M5)

All inequalities must be strict. Under these inequalities the mixed
term in (M4) is also `o(T^P)`: if the bracket is `o(T^P)`, then
`K eta^beta T=o(T^(P(1-theta)))` by the last inequality. The product
is therefore `o(T^P)`.

For fixed K, r can always meet the first and last conditions. No choice
of r or epsilon can enforce the middle condition on an unchanged A.
In particular a fixed positive baseline `A=C0` contributes `C0 T`,
which is much larger than `T^P` since RWO's P>3. SSD32 explicitly
retains this baseline in its zero-birth envelope certificate.

**Conclusion of the scale check.** The smoothing error is not the
obstruction. The original source, law identity, and original-contact
receiver comparison remain separate. A fixed classical-stage parameter
eta_j may be sent to zero after T, but one must then use the actual law
with that eta_j and retain its original source on that law.

## 3. Why SCM32 does not estimate RWO32's debt on its existing histories

There are three different objects:

1. SCM's source is an inequality for a nonnegative *envelope*, with
   averaged original-contact residue. Its selected coefficient depends
   on the full phase point through `delta_w^2 V_eta(t,x,v)`.
2. RWO uses an actual *forecast-only* row `q(t,Y,w)`,
   `Y=X+(T_*-t)V`, and the true original hinge `H_I(t,X,V)`.
3. SHF's debt `D_one(M)` is the net signed conditional-curvature
   functional evaluated on its own self-consistent entire history M.

SCM's phase row is not in RWO's forecast class without another argument.
Moreover a small source for an averaged envelope is not a small source
for the original hinge at the unshifted current phase point. None of
(M1)--(M5) supplies these two identifications. The native order remains
fixed T, inner classical limit first, outer sharp-family limit second.

## 4. A forecast-only inf-envelope with an explicit full-tail source

The following elementary construction removes the first mismatch at
the algebraic level; it leaves the contact mismatch visible.

Assume `g(t,x,v)` is bounded and classical on all needed contacts and s>=0, with

    0<=g<=1,
    (T+L_k)g<=s,
    lambda<=k(t,x,v,w)<=Lambda,
    k(t,x,v,w)=k(t,x,v,-w).                            (F1)

Let `c(t)=T_*-t`, fix `delta,b>0` and a deterministic vector v0, and set

    U(t,y)=inf_(a,v) {
        g(t,a-c(t)v,v)+|y-a|^2/(2delta)+b|v-v0|^2
    }.                                                (F2)

For a local source hypothesis, require every minimizing contact under
consideration to lie in the valid original source region. The theorem
below is not a license to evaluate the original equation at a remote
contact outside its domain. Full receiving values of g remain in use.

The infimum is attained for continuous g because the penalties are
coercive. It satisfies `0<=U<=1`, by taking `a=y,v=v0`. It is
semiconcave in y with constant `delta^(-1)`:

    delta_e^2 U(t,y)<=|e|^2/delta.                    (F3)

At every differentiability point of U in time, each active contact
`(a*,v*)`, with `x*=a*-c(t)v*`, obeys

    partial_t U(t,y)=Tg(t,x*,v*).                    (F4)

This follows from the envelope theorem, or from the two one-sided
comparison inequalities using the same contact. The relation `c'=-1`
is essential: differentiating `a*-c(t)v*` contributes `v* grad_x g`.

For every original physical mark w, use `(a*+c(t)w,v*+w)` as a
competitor at `y+c(t)w`, and its minus counterpart at `y-c(t)w`.
The original contact position remains EXACTLY x* at both receivers.
The y-penalty also remains unchanged. Thus

    delta_(c(t)w)^2 U(t,y)-delta_w^2g(t,x*,v*)
                   <=2b|w|^2.                       (F5)

The same excess is also <=2. Indeed, write
`C*=|y-a*|^2/(2delta)+b|v*-v0|^2=U-g(t,x*,v*)>=0`.
Since U<=1 and g>=0 at both true receivers, the excess is at most
`2-2C*<=2`. Consequently

    delta_(c(t)w)^2 U-delta_w^2g
                   <=2 min(b|w|^2,1).               (F6)

This is where boundedness and the full receiving tails enter. Integrating
the quadratic majorant alone on the stable tail would be invalid.

Define the forecast extremal generator using physical marks,

    P^-_c U=(1/2) integral [lambda (delta_(cw)^2U)_+
                       -Lambda (delta_(cw)^2U)_-] nu(dw).

At the active contact, its minimizing property and (F1), (F4), (F6) give

    partial_t U+P^-_c U
        <=s+C_(d,sigma)Lambda b^(sigma/2),             (F7)

where explicitly one may take

    C_(d,sigma)=|S^(d-1)|[1/(2-sigma)+1/sigma].

Indeed `(1/2) integral 2min(b|w|^2,1)nu(dw)` equals that constant
times `b^(sigma/2)`. The selected row is even and depends only on
`(t,y,w)`, so this is a genuine forecast-only source inequality.

At nonsmooth envelope points, (F7) is initially used at points of time
differentiability and Alexandrov twice differentiability in y, a set
of full spacetime measure by the fixed-stage local time Lipschitz bound,
spatial semiconcavity, and Fubini. At these points the small-mark
second differences are O(|w|^2). Spatial semiconcavity also makes the
gradient locally BV and its distributional Hessian a locally finite
measure. Its translation formula gives a local L1 second-difference
bound C_K|w|^2, so the negative fractional part is locally integrable
and the a.e. inequality can be convolved legitimately. One may regularize
in y to get the usable classical test, as described next. No unproved
pointwise fractional operator at a downward cusp is required.

## 5. Compatible smoothing and the actual-law scope

For a nonnegative probability mollifier in y supported on
`|e|/sqrt(2delta)<=eta`, set `U_eta=U*rho_eta`. The elementary
square-root envelope comparison gives

    |sqrt(U(t,y+e))-sqrt(U(t,y))|<=|e|/sqrt(2delta).

Thus SCM32's proof applies to physical shifts `c(t)w` with

    A_Q(t)=c(t)^2/(2delta),
    A=s+C_(d,sigma)Lambda b^(sigma/2).                 (F8)

Both `partial_t` and the physical increment at each fixed time commute
with this y-convolution. Its positive extremal Jensen error is exactly
the one in (M1). A smooth-sign selector with integrable regularizer
`epsilon min(|w|^k,1)`, `sigma<k<2`, adds `Cepsilon` and remains a
forecast-only row. One must construct the actual law for that selected
row and check the original source/contact stop; those are the usual
explicit law hypotheses, not consequences of the envelope algebra.

For any legitimate such law, stopped Dynkin gives the corresponding
version of (M1)--(M4). At an anchor `(x_i,v_i)` with `g(0,x_i,v_i)=0`,
choose `v0=v_i` and `y_i=x_i+c(0)v_i`; then U(0,y_i)=0 and
`U_eta(0,y_i)<=eta^2`. Separate original labels may use their separate
v0, as in SFS's separate-row setting. This does not identify the two
laws as one common phase Markov family.

## 6. The original-contact defect is quantitative and remains essential

At any minimizing contact of (F2), if `U(t,Y)<=H`, then

    g(t,x*,v*)<=H,
    |Y-a*|<=sqrt(2delta H),
    |v*-v0|<=sqrt(H/b).                               (F9)

For the actual phase point `(X,V)` with `Y=X+c(t)V`,

    |x*-X|<=sqrt(2delta H)
              +|c(t)|[sqrt(H/b)+|V-v0|].             (F10)

Thus a source estimate on U controls g at a selected contact, while
the true receiving decoder needs g at `(X,V)` and its true velocity
receivers. The two are not equal. Small but fixed displacements do
not imply a uniformly small error for the original sequence of
bounded classical fields without a uniform modulus of continuity;
assuming that modulus here would be circular.

Even the elementary source/localization scaling already illustrates
the tradeoff. Ignore regularization and native errors, start at U=0,
and use the certificate

    E U(T)<=C T b^(sigma/2).                          (F11)

The mean-square velocity-contact displacement certificate obtained
from (F9) is

    E|v*-v0|^2<=C T b^(sigma/2-1).                   (F12)

This statement concerns a measurable minimizing selection evaluated
on the actual law where it is legitimate; it does not estimate
`V-v0`, nor replace the original source by a contact source. For
`b=T^r`, the two powers are

    source:     T^(1+r sigma/2),
    contact:    T^(1-r(1-sigma/2)).                   (F13)

Demanding only `source=o(T^P)` and `contact=o(1)` requires

    2(P-1)/sigma < r < 2/(2-sigma),

which is feasible exactly when `P<2/(2-sigma)`. For RWO's P this
elementary compatibility requires sigma>sqrt(3) in dimension one
(where this relevant range has sigma>1), and
`sigma>(3+sqrt(57))/6` in dimensions at least two. These are only
feasibility thresholds of these two upper-bound certificates. They
are NOT new Hölder theorems or lower bounds on the actual source.

For the unrestricted intermediate orders the displayed certificates
cannot simultaneously deliver those two objectives. Even in the
feasible near-order-two range, (F10), actual V, the original receiving
fiber, and the fixed-T native limiting order still have to be handled.

## 7. Next executable question

The new algebraic question is whether the *same original two-field
source* supplies more than the generic certificate (F11), for example
a contact-fidelity identity that controls the displacement in (F10)
relative to the original receiver geometry. Alternatively, one can
seek a projected dual estimate directly for the original hinge,
using its original positive carré reserve. Neither replacing the
original field by (F2) nor making eta arbitrarily small proves the
SHF32/RWO32 same-history source gate.
