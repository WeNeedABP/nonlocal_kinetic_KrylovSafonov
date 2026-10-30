# A Gaussian observation pays the centered bridge error away from the diagonal

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: proved Poincare contraction and actual conditional-mixture estimate;
independent audit requested. The matched current/future scale remains critical.

Inputs: GTC, [BIE](bridge_intrinsic_coefficient_energy.md),
[UFS](clock_universal_bridge_flux_score.md), and
[BIF](bridge_initial_fraction_energy.md). This note uses the exact zero
mean of UFS's error before estimating its observed square. It does not
assert a vanishing first moment.

## BCG1. The actual interior law has a structural Poincare constant

For one frozen bridge, the Brownian-coordinate law at fraction u has
density `g_u h(u,.)/h(0,0)`. This density ratio lies between fixed positive
constants a and b. For every smooth test phi, minimizing over its constant
value and using the Gaussian Poincare inequality gives

    Var_(p_B)(phi)<= (b/a) u E_(p_B)|grad phi|^2.

The map `Y=sqrt(Q)F(u,B_u)` has Lipschitz constant at most `sqrt(Q)b`.
Applying the preceding inequality to phi composed with that map yields

    C_P(Law(Y))<=(b^3/a)Q u<=C_structure q u.              (BCG1)

Translation by the pre-jump velocity changes no constant. No smoothness
of the pre-jump law, or of the row across pre-jump states, is used.

## BCG2. Centered labels contract under Gaussian observation

Let a probability law P on R^d have Poincare constant c_P<infinity.
Let e be any centered vector-valued L2(P) label, `E_P e=0`. If an
independent Gaussian N has covariance B>0, then

    E|E[e(Y)|Y+N]|^2
        <= c_P/[c_P+lambda_min(B)] E|e(Y)|^2.             (BCG2)

Here and below the zero-c_P case follows by continuity or directly.
A self-contained proof is as follows. First add an isotropic Gaussian
of covariance t I, writing

    p_t=P*g_t,    q_t=(e P)*g_t,
    D(t)=integral |q_t|^2/p_t.

The common heat equation with actual covariance t gives

    D'(t)=-integral p_t |grad(q_t/p_t)|^2.                (BCG3)

The convolution law has Poincare constant at most c_P+t. Indeed,
conditional variance over the Gaussian and then the Poincare inequality
for P give this sum; Jensen pays the derivative of the conditional mean.
The posterior label q_t/p_t has mean zero. Therefore

    D'(t)<=-D(t)/(c_P+t).

Integrate from zero, using `D(0)<=E|e|^2`, to obtain
`D(t)<=c_P/(c_P+t) E|e|^2`. Smooth bounded labels and positive Gaussian
regularization prove the chain rule first; L2 contraction, approximation
and lower semicontinuity give the stated general version. Finally split
B into `lambda_min(B)I` plus a positive semidefinite remainder and use
conditional Jensen for the additional Gaussian channel. This proves
BCG2. The proof does not suppose P is Gaussian.

## BCG3. Full phase observation reduces to a velocity sufficient statistic

At a fixed frozen pre-phase point z_0, observe

    Z=z_0+L_0 Y+N_S,
    L_0=(0,I_d)^T,     S>0.

Put `ell=L_0^T S^(-1)L_0` and `B=ell^(-1)`.
The statistic

    T=ell^(-1)L_0^T S^(-1)(Z-z_0)=Y+N_B

is sufficient for Y. To verify this directly, the residual
`Z-z_0-L_0T` is a centered Gaussian independent of N_B and of Y: its
cross covariance with N_B is zero. It adds no information about e(Y).
Applying BCG1--2 therefore gives

    integral |[(e P)*G_S](z)|^2/[P*G_S](z) dz
       <= C min(1,q u ||ell||_op) E_P|e|^2.              (BCG4)

The notation means convolution of the phase law supported on
`z_0+L_0Y`; it does not require that law to have a full phase density.
The estimate is uniform in z_0 and in the frozen row. For scalar-block
S, ell is a scalar multiple of I and is exactly the current-direction
Gaussian leverage used in the clock rectangle.

## BCG4. UFS's error is centered, and mixtures preserve the gain

For an even tilt, b and Delta F are odd in the Brownian coordinate,
J-I is even, and the tilted Brownian density is even. Every summand in
UFS's R is odd. Consequently

    E R_u=0,    E e_u=0,
    e_u=(sqrt(Q)/q)R_u.                                  (BCG5)

The same conclusion follows by integrating the combined flux identity
and using the centered bridge increment. At every u<1 the derivatives
are smooth with Gaussian tails, so that integration has no boundary
term.

Apply BCG4 separately at every frozen prehistory and then mix those
components. If m_S is the observed phase density and E_S its UFS error
density, the perspective inequality (conditional Jensen) gives

    integral |E_S|^2/m_S
       <=C min(1,q u ||ell||_op)
                    integral E_(component)|e_u|^2 dpi.   (BCG6)

The prior can be arbitrary and singular; it is the actual one at the
current mark. The observation covariance is common to these components,
as in a clock-conditioned Gaussian rectangle.

For example if S=S(u) and `||L_0^T S(u)^(-1)L_0||<=L` for all u,
BIF's full-fraction error energy gives

    q integral_0^1 integral |E_S|^2/m_S dz du
       <=C min(1,q L) integral Ent(component) dpi.        (BCG7)

Thus a bridge much smaller than the effective future observation
variance has a genuine additional factor q L. No artificial current-mark
weight was inserted to obtain this gain.

One can combine BCG6 with BPR's actual-current density upper bound to
obtain power-weighted versions. Their fine-lag integrability must be
checked with the resulting leverage; BCG7 alone is an unweighted
quadratic-error statement.

## BCG5. Why only one cancellation was used

The first error moment is generally

    E[Y tensor e_u]
      =(Q/q){u^(-1) E[F_u tensor F_u]-E[J_u^2]}.          (BCG8)

This follows by multiplying the UFS combined score by Y and integrating
one derivative. The martingale identity
`E[F_u tensor F_u]=integral_0^u E[J_r^2]dr` does not equate its time
average with its value at u. Hence BCG8 need not vanish. A second-order
Gaussian cancellation cannot be asserted solely from evenness.

## BCG6. The remaining scale issue is explicit

For a scalar future variance scale R, the gain in BCG7 has the form
`min(1,C q/R)`. Its integral against the stable-clock intensity is

    integral_0^infinity min(1,q/R) q^(-1-theta)dq
                    =[1/(1-theta)+1/theta]R^(-theta),
    theta=sigma/2.

If R is a future stable-clock scale over a physical lag h, its negative
moment of order theta is proportional to h^-1. Thus the new centered
estimate pays far smaller current marks and removes their spurious
unweighted infinite rate. It still leaves a critical matched-scale
lag integral unless additional signed or evolving-prior information is
used. No assertion that this critical term telescopes is made.

The gain is fully compatible with the frozen-prior obstruction and with
UFS's universal incoming-current identity. It is a new paid component,
not a spatial trace or a complete solution.
