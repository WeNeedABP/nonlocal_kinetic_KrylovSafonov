# Spatial Moreau smoothing pays weighted fan work at each fixed radius

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **SMF31**, version 2.
Status: proved smooth auxiliary weighted-source estimate, including the
true minimizing-position current; independent audit requested. The
uniform rough/nonunique-contact passage remains open. No native
closure is claimed.

Version 1, blob `e91d205b76f126d373aa024622ab7b1684478c63`, is preserved
in `versions/communication_spatial_moreau_weighted_fan_source_v1.md`.
Version 2 distinguishes the two parameter derivatives in Section 5
and adds the parent's true-Y current and its full cofactor ledger.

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
The UNCONDITIONED initial-parameter derivative of Y(t,X_t,C_t) is
Y_x J+Y_c, which need not be nonnegative. However at FIXED TERMINAL
c, the Brownian-bridge parameter derivative is instead Y_x W>=0.
This distinction yields the useful true-Y current below. Section 4
remains the limitation of the old X-current truncation argument;
it is not a limitation of the new fixed-delta Y-current calculation.

## 6. The true minimizing-position current has a common floor

This section uses a freshly constructed fan with an independent
Gaussian prior Z of mean zero and variance L^2. Its source and
height estimates are rederived on that law; no compact-prior
expectation is transferred. The Gaussian score is zeta=Z/L^2.
The anchor competitor gives U_0<=C(1+Z^2), so all ordinary polynomial
moments used in Section 2 remain finite. The proof of Sections 2--3
therefore gives the same finite fixed-delta bounds on this fan.
Its FRC terminal Gaussian score is

    xi=(C_t-Z)/(2a^2t),   s=zeta-xi.                    (SMF19)

On a warm strip t>=t_0>0, s is a fixed linear function of Z,C_t.
The full-state spatial Stein identity on the actual law is

    E[W partial_x phi(t,X,C)]=E[s phi(t,X,C)].            (SMF20)

Put

    A_*=Y_x=1-delta U_xx>=0,
    tildeW=A_* W>=0,
    tilde m(dy dc)=E[tildeW delta_(Y(t,X,C),C)](dy dc).
                                                               (SMF21)

Condition on Z=z,C_T=c and use the original Brownian-bridge
decomposition, with its paid drift as in BRF31. At fixed beta,c,

    partial_z Y(T,X_T(z,c,beta),c)=A_* W>=0.             (SMF22)

The endpoint correction is bounded by

    E_beta |Y(T)-X_T|<=sqrt(2delta E_beta U_T)
                                           <=C sqrt(delta)R
                                                               (SMF23)

at the same good remote endpoints z_-,z_+ as BRF. Its bridge moment
bound is independent of delta. Choose one sufficiently small FIXED
delta, then a sufficiently large FINITE R and the same a=o(R).
The signed outward ramp and (SMF23), by Markov's inequality with
slightly enlarged endpoint margins, give

    P_beta{Y(T;z_-,c)<=-J, Y(T;z_+,c)>=J}>=1/2,
                                                    |c|<=C_0.    (SMF24)

The threshold for delta is structural for the fixed warm time strip;
it does not depend on the native index. The Gaussian prior density
p_L is strictly positive on [-2R,2R]. Hence the conditional area
formula with weight A_* W, exactly as in BRF, yields

    tilde f_i(T,y,c)>=j_G/2,
       |y|<=J, |c|<=C_0,
    j_G=inf_(|z|<=2R, |c|<=C_0)
                          p_L(z)gamma_(2a^2T)(c-z)>0.   (SMF25)

The full Gaussian price is retained in j_G. Both colors therefore
have a common positive current at the SAME TRUE MINIMIZING position
y and the same terminal center c. No small-distance comparison of
two different minimizing spatial points is needed in this step.

## 7. Cofactor height and the exact weighted source identity

Continue on the fresh Gaussian-prior fan. Suppress the time and put

    p=U_c, q=U_x,
    D_*=U-delta q^2/2=h(t,Y,V)+b(V-C)^2>=0,
    F_*=U+delta q^2/2,             U<=F_*<=2U,
    G=H+a^2U_cc.                                      (SMF26)

The spatial Stein identity applied to Uq gives the exact formula

    E[tildeW U]
          =E[WU]+delta E[Wq^2]-delta E[sUq]
          <=3E[WU]+sqrt(2delta) E[|s|U^(3/2)].           (SMF27)

Similarly

    E tildeW=E W-delta E[sq]
                    <=E J+sqrt(2delta)E[|s|sqrt(U)].    (SMF28)

Thus the weighted height and mass of the TRUE Y-current are finite
uniformly in the native index at fixed delta. These identities require
only the already paid smooth-stage quantities and Gaussian moments.

For the receiving source itself, differentiate the smooth material
identity U_t+Vq=H once in x. Along the actual process,

    dq=[H_x-V_x q+a^2q_cc]dt+sqrt(2)a q_c dB,
    dW=(V_x W+Q/t)dt.                                  (SMF29)

Apply Itô's formula to W F_*. There are two useful spatial
integrations by parts, both on the SAME original law:

    E[W(H+delta q H_x)]
                         =E[tildeW H]+delta E[sqH],

    E[W(U_cc+delta q q_cc+delta q_c^2)]
          =E[W(A_* U_cc+delta q_c^2)]+delta E[sqU_cc].   (SMF30)

The second equality uses q_cc=partial_x U_cc; it does not assume a
bound on a third derivative. The joint envelope PSD in (SMF18) gives

                A_* U_cc+delta q_c^2<=2b A_*.            (SMF31)

Finally, since V_x=-p_x/(2b) and partial_x D_*=A_* q,

    E[V_x W D_*]
       =-E[s pD_*]/(2b)+E[tildeW p q]/(2b).              (SMF32)

Combining these exact identities yields

    d/dt E[W F_*]
      =E[tildeW H]+delta E[s qG]-E[s pD_*]/(2b)
         +E[tildeW p q]/(2b)
         +a^2E[W(A_* U_cc+delta q_c^2)]+E[Q F_*/t].     (SMF33)

Every term in (SMF33) belongs to the fresh actual joint-Moreau fan.
In particular no derivative H_x, no derivative P_x, and no source
under a future-conditioned process remains on its right side.

## 8. The ordinary score work is paid, hence so is true-Y curvature

Here is the ordinary Lyapunov payment needed for delta E[s qG].
From (SMF4) and U_cc<=2b,

    G_+<=C(1+U).

For integers m,n sufficiently large, apply Itô's formula to

    (1+U)^m (1+Z^2+C^2)^n.

Its G term is m(1+U)^(m-1)(1+Z^2+C^2)^n G. The other terms are
bounded in absolute expectation by the ordinary polynomial moments,
using |U_c|^2<=4bU and the constant center diffusivity. Since the
function is nonnegative, integrating its identity bounds the negative
G term by its initial moment, the already bounded positive G term,
and those other terms. Therefore

    E integral_(t_0)^T |s_t|sqrt(U_t)|G_t|dt
                                                      <=C. (SMF34)

The constant is uniform in delta and the native index at fixed
source, prior, horizon and t_0. For example choose m,n so that the
positive weight dominating |s|sqrt(U) is below the G coefficient.
This proof uses G directly and does not incorrectly infer separate
absolute bounds for H and U_cc from their sum.

Integrate (SMF33) over [t_0,T] and insert the source bound (SMF4).
The terminal energy E[W F_*](T) is nonnegative and can be discarded
with its correct sign; its initial energy at t_0 is at most
2E[UJ](t_0). The diffusion is bounded ABOVE by (SMF31), exactly the
direction needed to pay the negative source. The remaining terms obey

    |p q|/(2b)<=sqrt(2/(bdelta)) U,
    |pD_*|/(2b)<=b^(-1/2) U^(3/2),
    Q F_*/t<=2J U/t_0.

Equations (SMF11), (SMF27)--(SMF28), and (SMF34) consequently give

    E integral_(t_0)^T tildeW P_R dt<=C_(delta,t_0,T,L,a),
    E integral_(t_0)^T tildeW(1+U+P_R)dt<=C_(delta,t_0,T,L,a).
                                                               (SMF35)

These constants are finite at the SINGLE fixed delta used in (SMF24).
The true receiver radius R is prescribed before the native limit;
all additional compact/height-tail comparisons must use these actual
weighted estimates. The argument has paid the cofactor-weighted
receiving work, not merely its unweighted counterpart.

## 9. What is closed, and the essential native passage still missing

Within this globally smooth actual-minimizer class, the common
true-Y current (SMF25) and its own source/height payment (SMF35) give
the correct conditional native overlap mechanism: if the two original
complementary fields supply the usual same-y receiving decoder error
O(alpha)(1+U+P_R), that error integrates to zero against the common
part of the two true-Y currents. Its strictly positive mass yields
the desired contradiction. This is at one fixed spatial radius, so
the scale conflict of Section 4 is avoided for this new current.

There is, however, an essential unresolved hypothesis. A globally
unique quadratic proximal minimizer for EVERY phase center is a strong
convexity/contact condition; generic rough native fields do not acquire
it merely by smooth approximation. Completing a discontinuous
minimizer map or smoothing its dual can fill gaps with points which
are not true minimizers of the original h. The source (SMF4), and the
native receiving fidelity at that point, cannot then be assigned to
the filled current. Likewise the finite original source box and any
allowed local selector construction must be retained in a passage.

Thus (SMF35) is a proved smooth cofactor ledger and locates the new
exact remaining obligation: a law-compatible rough/nonunique-contact
construction preserving its positive true-Y current and weighted
original-source payment. It is not a claimed solution of the full
Hölder target. The complementary global-unique-selector restriction
is separately investigated by the alternative worker.
