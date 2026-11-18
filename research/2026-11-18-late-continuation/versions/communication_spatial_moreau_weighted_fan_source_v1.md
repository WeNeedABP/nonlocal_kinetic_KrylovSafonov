# Spatial Moreau smoothing pays weighted fan work at each fixed radius

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **SMF31**, version 1.
Status: proved smooth auxiliary estimate and explicit remaining scale
comparison; independent audit requested. No native closure is claimed.

This implements the parent's spatial-Moreau proposal. Its useful
feature is an exact material identity at the true joint minimizer.
It closes the previously unpaid mixed term in BRF31 at every fixed
positive spatial radius. Its current quantitative cost does not close
the native spatial comparison when that radius tends to zero.

## 1. The same original source, at the true joint minimizer

Use BRF31 v1, blob `4fd0b42c08b10d3ecfb0f668307007a94e0646b6`, and its
fully stated smooth-source scope. In particular h>=0 and

    (partial_t+v partial_x+L_k)h<=A,
    k(w)=k(-w), lambda<=k<=Lambda,

with the original full receiving tails. For delta>0 define

    U(t,x,c)=inf_(y,v)
                [h(t,y,v)+(y-x)^2/(2delta)+b(v-c)^2].    (SMF1)

Assume a globally defined smooth unique actual minimizer (Y,V), with
the usual localized differentiability/integrability needed below.
This is a conditional smooth theorem; the joint envelope need not
have a smooth selector for an arbitrary native field. Its source
must remain valid at the actual minimizing (Y,V), including any
original exit limitation. Nothing here extends a box source for free.

The envelope identities are

    U_x=(x-Y)/delta=h_x(t,Y,V),
    U_c=2b(c-V)=h_v(t,Y,V),   U_t=h_t(t,Y,V),
    U_t+V U_x=H:=Th(t,Y,V).                              (SMF2)

There is NO transport error from evaluating the source at Y rather
than x: the derivative U_x is exactly h_x at the minimizer.
Nonnegativity and the two quadratic penalties give

    |U_x|^2<=2U/delta,   |U_c|^2<=4bU,
    U_cc<=2b,           V_c>=0.                         (SMF3)

Fixing the minimizing Y and comparing all receiving velocities gives
the same full negative-curvature estimate as BSC31:

    H<=A+C_b U^(1-sigma/2)-(lambda/2)P_R.                (SMF4)

Here P_R is the genuine prescribed finite positive receiving integral
of h at (t,Y,V). The negative part is bounded using
`delta_w^2 h>=-2 min(bw^2,h(t,Y,V))`, and h(t,Y,V)<=U. The full
negative tail is paid; the receiving row is the source row at (Y,V).

## 2. Actual fan and ordinary height moments

Run the actual center C_t=Z+sqrt(2)a B_t and physical comparison
position X'=V(t,X,C), from an anchor x. The process chooses the joint
minimizer of h at the current comparison phase; no old SOF occupation
budget is transferred to this different selector. Instead its full
work is derived afresh from (SMF2)--(SMF4):

    dU=[H+a^2U_cc]dt+sqrt(2)a U_c dB.                   (SMF5)

The independent prior p_L(z)=L^(-1)cos^2(pi z/(2L)), |z|<L,
has score zeta=-p_L'/p_L and E zeta^2=pi^2/L^2.
If the original initial anchor height and velocity are bounded,
then by using that anchor as a competitor

    U(0,x,z)<=h(0,x,v_*)+b(v_*-z)^2<=C(1+L^2).

Thus for each fixed p>=1 and finite horizon T, the sublinear source
bound, |U_c|^2<=4bU, and Itô/BDG with localization imply

    sup_(t<=T) E U_t^p + E sup_(t<=T) U_t^p
                            <=C_(p,T,L,a),             (SMF6)

uniformly in delta and in the native/classical index under these
source hypotheses. One may use (1+U)^p to avoid an artificial
singularity at U=0. The same estimates conditionally on each fixed
Z=z in the prior support are uniform there. The positive source
integral has the usual unweighted bound from (SMF4)--(SMF5).

The original finite receiving seed gives sharper averaged entrance
bounds when needed: U(0,x,z)<=D(0,x,z). Hence the common remote
endpoints and the conditional bridge proof of BRF31 remain valid,
with constants INDEPENDENT of delta. In particular the two joint
Moreau fans have the same positive common completed-current floor
on a prescribed compact x,c rectangle, after fixing L,R,a,T.

## 3. Weighted source work now closes at each fixed delta

Let J=partial_Z X>=0, and use the same Q,W=J-Q as FRC31/BRF31.
Write p=U_c and q=U_x. The exact BRF weighted-height identity is

    d/dt E[UJ]+(lambda/2)E[J P_R]
       <=E[J(A+C_b U^(1-sigma/2)+a^2U_cc)+U]
                     +(1/(2b))E[p^2+Jpq-zeta Up].      (SMF7)

It uses the ACTUAL independent-prior integration by parts, not a
conditional selected law. The formerly uncontrolled term satisfies

                  |Jpq|/(2b)<=sqrt(2/(bdelta)) JU.       (SMF8)

Also p^2/(2b)<=2U, U^(1-sigma/2)<=1+U, and U_cc<=2b.
The score term is bounded by

    E|zeta Up|/(2b)
        <=b^(-1/2)||zeta||_2 (E U^3)^(1/2).

There is a uniform finite bound for E J independent of delta:
the initial-parameter Stein identity and X'=C-p/(2b) give

    E J_t=t-(1/(2b))E[zeta integral_0^t p_s ds],
    E J_t<=t+C_(b,T,L) sup_s(E U_s)^(1/2).              (SMF9)

The smooth differentiations can first be made with bounded derivatives
and a prior strictly inside its endpoints; integration by parts then
passes using nonnegativity of J and the displayed moment bounds.
Equivalently, the integral of the derivative of a monotone X(z)
against p_L is bounded by its endpoint-integrable integration-by-parts
formula. No uniform integrability of a limiting response is asserted.

Put F(t)=E[U_t J_t]. Since F(0)=0, (SMF6)--(SMF9) give

    F'(t)+(lambda/2)E[J_t P_R(t)]
            <=C_0+[C_1+sqrt(2/(bdelta))]F(t),           (SMF10)

where C_0,C_1 depend on the fixed source and fan parameters but not
on delta or the native index. Gronwall and integration therefore imply

    sup_(t<=T) E[U_t J_t]
              +E integral_0^T J_t P_R(t)dt
                     <=C exp(C T/sqrt(delta)).           (SMF11)

The finite multiplicative polynomial in delta^(-1/2) from integrating
(SMF10) is absorbed by increasing C on 0<delta<=1. Since 0<=W<=J,
the same bound holds with W in place of J. This is a genuine new
weighted receiving-work estimate for the actual joint-Moreau fan.
Its source is at the actual minimizing (Y,V), not at (X,V).

## 4. Why its present bound does not close the native comparison

Let eta_T be the common completed W-current on a compact comparison
rectangle. Its positive warm-time mass m_* from BRF31 is independent
of delta. Equation (SMF11) gives, for example,

    integral eta_T{U_i>H}dT
                       <=C exp(C T/sqrt(delta))/H.       (SMF12)

On U_0,U_1<=H and a common comparison x, the true minimizing spatial
points satisfy

                   |Y_0-Y_1|<=2sqrt(2delta H).           (SMF13)

The native sharp comparison, including its true receiving error,
operates at Y_0,Y_1, rather than the common comparison x. Its small-
alpha logarithmic form requires a separation small enough relative
to the paid native heights and receiving constants. The sufficient
height-truncation strategy in BRF therefore asks for a condition of
the form

    H>=C exp(C T/sqrt(delta))/m_*,
    delta H<=c exp(-C' H).                              (SMF14)

These particular sufficient bounds cannot be made compatible by
taking delta small. The first displayed upper estimate for the tail
requires an exponentially large chosen threshold, whereas the
second requires a radius exponentially small in that threshold.
This is a failure of this quantitative truncation proof, not a lower
bound on the true tail and not a counterexample to a native theorem.

One can instead integrate the logarithmic sharp comparison without
a height cutoff. The same available work bound gives only a statement
of the schematic form

                 m_* log(1/delta)<=C exp(C/sqrt(delta)),

which is also compatible at every small delta. No contradiction is
obtained from the proved constants alone. A sharper signed estimate,
or a comparison involving the actual minimizing spatial images,
would be needed to use (SMF11) for the target.

## 5. Two exact refinements and their current limits

For a time-dependent positive radius delta(t), the envelope has the
additional material term

                       -delta'(t) U_x^2/2.              (SMF15)

If delta'>0, this term times J absorbs the mixed term:

    J[pq/(2b)-delta' q^2/2]
                  <=J p^2/(8b^2 delta')<=JU/(2bdelta'). (SMF16)

Thus this elementary variant replaces the exponent's integrand
delta^(-1/2) by a multiple of 1/delta'. However

    integral_0^T dt/delta'(t)
                >=T^2/[delta(T)-delta(0)]               (SMF17)

by Cauchy--Schwarz. A small terminal spatial radius still gives a
large cost by this particular argument. No sign is discarded in
(SMF15); a decreasing radius makes that term positive instead.

Finally the joint quadratic envelope has the matrix semiconcavity

    Hess U<=diag(1/delta,2b).

Consequently its minimizer response satisfies

    Y_x>=0, V_c>=0, Y_c=2bdelta V_x,
                     Y_x V_c>=2bdelta V_x^2.             (SMF18)

These are exact pointwise identities/inequalities on a smooth branch.
They may be useful for an actual minimizing-Y current. They do not
show that Y(t,X_t,C_t) has the same ordered parameter current as X_t;
its parameter derivative is Y_x J+Y_c, which need not be nonnegative.
Thus replacing the comparison X-image in BRF by its true minimizing
Y-image remains an additional mathematical obligation.
