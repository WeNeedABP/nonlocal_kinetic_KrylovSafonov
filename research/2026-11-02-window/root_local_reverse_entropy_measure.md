# A local spacetime entropy measure from the reverse source projection

Date: 2026-11-02. Author: /root. Status: complete auxiliary derivation;
independent audit requested. This strengthens RBE's time marginal to a
local spacetime identity. It does not bound the spatial entropy current
at the uniform scale needed by the original problem.

## LRE1. Scope and the local entropy flux

Use the selected EOS scalar law, its whole ordinary velocity graph,
the actual ASP source, and the fixed-h trace objects of RBE. Write
M_t=Law(X_t), u(t,x) for the ordinary graph velocity, and
`a_h(t,x)=E[T_h(t)|X_t=x]`. Thus the recent base measure is a_h M_t.
The source rate is lambda, the mark probability is Gamma, and c=1/h.
Use buffered compact time strips and the bounded-jump/H6 moment
scope already paid for this law. In particular X is continuous and
absolutely continuous along every path, with derivative V.

Let Phi be C2, convex on [0,infinity), with bounded second derivative
and at most quadratic growth. Define the spacetime entropy measure
and its flux by

`E_h^Phi(dt,dx)=Phi(a_h(t,x))dt M_t(dx)`,
`F_h^Phi(dt,dx)=u(t,x)Phi(a_h(t,x))dt M_t(dx)`.

Both are locally finite. Fixed-h all-order Poisson tag moments,
the reverse-projection supremum moments, and the velocity moments
pay the flux, including a little integrability beyond L1. For the
main entropy `psi(a)=(1+a)log(1+a)-a`, this payment is weaker than
the displayed quadratic bound.

## LRE2. Localizing reverse Ito introduces no new jump trace

Take a compactly supported smooth test phi(t,x). On a reverse window
r=b-t, multiply the Ito formula for Phi(Y_r) in RBE by
`phi(b-r,X_(b-r))`. The latter process is continuous of finite
variation in the reverse filtration, with differential

`-[phi_t+V phi_x](b-r,X_(b-r))dr`.

There is no quadratic covariation or jump cross term with this
factor. Its value at a source is the single value phi(tau,X_tau),
since position does not jump. The martingale integrand remains
reverse predictable after localization; fixed-h moments remove the
localization exactly as in RBE. A finite partition into windows of
length at most 2h makes all internal time faces cancel.

Let R_Phi,non be RBE's pathwise nonnegative reverse convex
dissipation with the genuine source events removed. Push it into
physical spacetime along the continuous position path and average:

`mathcal R_h^Phi(B)=E int 1_B(t,X_t) dR_Phi,non(t)`.

This is a well-defined locally finite nonnegative Radon measure.
The resulting distributional identity is

`partial_t E_h^Phi+partial_x F_h^Phi
 =-c a_h Phi'(a_h)dt M_t
   +E sum_source [c Phi'(g_tau)-D_Phi(a_tau||g_tau)]
                                             delta_(tau,X_tau)
   -mathcal R_h^Phi`.                                      (LRE1)

Here a_tau is the predictable incoming trace and g_tau the genuine
physical post-source temporal trace. In particular there is no use
of an arbitrary point value of a_h at the receiving phase. With tests
reaching an endpoint, the same calculation has the two entropy faces
from RBE. Compactly supported tests in LRE1 suppress them only because
the tests vanish there.

## LRE3. The spatially observed entropy flux has the required limit

At positive common spatial Gaussian scale epsilon, write
`M_e,N_e,J_e,JN_e` for the old/recent densities and fluxes,
`a_e=N_e/M_e`, and `j_e=JN_e-a_e J_e`. Direct differentiation of
the two base continuity equations gives the LOCAL identity

`partial_t[M_e Phi(a_e)]
 +partial_x[J_e Phi(a_e)+j_e Phi'(a_e)]
 =j_e partial_x Phi'(a_e)+c M_e(lambda-a_e)Phi'(a_e)`. (LRE2)

The flux on the left is equivalently

`J_e[Phi(a_e)-a_e Phi'(a_e)]+JN_e Phi'(a_e)`.          (LRE3)

The extra flux j_e Phi'(a_e) must be retained at positive observation;
the nonlocal-in-space current in RBE alone does not show it vanishes.
Here its weak limit is paid as follows. Realize the observation as
Y=X+epsilon G with one independent Gaussian. Ordinary posterior
recovery gives `a_e(t,Y)->a_h(t,X)` in probability and in every fixed
finite Lp allowed by the Poisson tag moments. Express a compact-test
pairing of LRE3 as

`E phi(t,Y){V[Phi(a_e)-a_e Phi'(a_e)]+T_h V Phi'(a_e)}`.

The velocity and tag moments give uniform integrability. Passing to
the limit and conditioning on X, where V=u and E[T_h|X]=a_h, yields
exactly `E phi(t,X)u Phi(a_h)`. The entropy and reaction terms pass
by the same conditional-moment argument. Thus no spatial derivative
of the unsmoothed posterior is required for this convergence.

## LRE4. Exact local current and a one-sided measure bound

It follows from LRE2--3 that the observed currents have the unique
distributional limit

`mathcal C_h^Phi=partial_t E_h^Phi+partial_x F_h^Phi
                         +c(a_h-lambda)Phi'(a_h)dt M_t`.

Combining LRE1 with true source compensation and the RBE scalar
identity identifies this distribution as a finite signed measure:

`mathcal C_h^Phi
 =E sum_source [D_Phi(a_tau+c||a_tau)
                         -D_Phi(a_tau+c||g_tau)]delta_(tau,X_tau)
   -mathcal R_h^Phi`.                                      (LRE4)

Its source part is absolutely continuous with respect to dt M_t:
its density is the actual mark average

`lambda int [D_Phi(a_h+c||a_h)
            -D_Phi(a_h+c||g_h^src(t,x,u(t,x)+w))]Gamma(dw)`.

For psi, the scalar maximum checked in RBE therefore gives the
LOCAL measure inequality

`mathcal C_h^psi <= lambda h^(-1)log(1+1/h) dt M_t`. (LRE5)

In particular its positive part is dominated by that ordinary base
measure. A singular spacetime contribution can only have a negative
sign. ARE's actual accepted/rejected annulus completion can be applied
under the same nonnegative local test and yields its sharper scalar
envelope, with the same leading logarithmic limitation.

## LRE5. What the local measure does not yet authorize

This result gives a genuine local entropy current, including its
normal flux and its true source trace. It does not give a uniform
total-variation bound for the spatially observed current measures;
only their distributional limit is identified. Nor does it identify
the support of that limiting defect with the singular pressure.

In particular QEV's regular-pressure energy estimate contains the
factor q. On the relevant regular pressure branch this factor
vanishes in the completed chart. AGT supplies posterior value traces
there, but does not bound the receiving derivative. It is therefore
invalid to conclude from QEV and the finite signed limit that the
ordinary-base positive part of LRE4 is zero.

A valid localization or chain rule proving that additional support
statement would be useful: LRE5 would then give a favorable sign.
At present that is a concrete remaining mathematical obligation,
not a consequence of this local Ito calculation.

Dependencies: EOS, ASP, RTP/RCT/SRG, RBE5007e48bfa7d942b4b23831442a2ebb1693fe592,
and the actual moment scope. No source/pressure phase overlap is
assumed or concluded here.
