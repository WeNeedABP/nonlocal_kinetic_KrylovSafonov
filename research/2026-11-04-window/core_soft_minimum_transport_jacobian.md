# Soft velocity minima and the exact transport Jacobian debit

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: SSI. Status: exact smooth identities and a scoped
finite-height diagnostic. No endpoint-coverage theorem for the
native limiting fields is claimed.

This concerns the possible softening of FLR/CFE velocity minimizers.
The purpose is to identify the term that a continuous endpoint-map
argument would have to pay.

## SSI1. A compact smooth setup

Fix a smooth nonnegative compactly supported probability density
\(\chi(v)\), positive on the interior of its support. Let \(h(t,x,v)\)
be finite and sufficiently smooth on the source region and this
fixed velocity compact. All derivatives and flows below are considered
on a compact region where they exist, or up to its first exit.
Fix \(B,\epsilon>0\), and set
\[
 Z_\epsilon(t,x,c)=
 \int\chi(v)e^{-[h(t,x,v)+B|v-c|^2]/\epsilon}\,dv,
\]
\[
 H_\epsilon=-\epsilon\log Z_\epsilon,\qquad
 \beta_\epsilon=E_\epsilon[v],
\]
where \(E_\epsilon\) is expectation under the displayed normalized
Gibbs probability. In particular all differentiations under the
integral are justified on the chosen classical compact. No original
Borel far receiving values are smoothed by this definition.

Direct differentiation gives
\[
 \partial_tH_\epsilon=E_\epsilon[h_t],\qquad
 \nabla_xH_\epsilon=E_\epsilon[\nabla_xh],
\]
\[
 \partial_{x_j}(\beta_\epsilon)_i
       =-\epsilon^{-1}\operatorname{Cov}_\epsilon(v_i,h_{x_j}),
                                                               \tag{SSI1}
\]
and
\[
 D_c\beta_\epsilon
       =(2B/\epsilon)\operatorname{Cov}_\epsilon(v).      \tag{SSI2}
\]
Thus \(D_c\beta_\epsilon\) is positive semidefinite.

Summing the covariance identity proves the exact transport relation
\[
 (\partial_t+\beta_\epsilon\cdot\nabla_x)H_\epsilon
 =E_\epsilon[(\partial_t+v\cdot\nabla_x)h]
                   +\epsilon\,\operatorname{div}_x\beta_\epsilon.
                                                               \tag{SSI3}
\]
There is no estimate or sign assumption in this identity.

If the actual source equations have
\(Th+L_{k(t,x,v,\cdot)}h\le a(t,x,v)\), then SSI3 gives
\[
 (\partial_t+\beta_\epsilon\cdot\nabla_x)H_\epsilon
 \le E_\epsilon[a-L_{k(t,x,v,\cdot)}h]
                   +\epsilon\,\operatorname{div}_x\beta_\epsilon.
                                                               \tag{SSI4}
\]
The average of the original-row collision term is retained literally.
It is not identified with a collision operator on \(H_\epsilon\).

## SSI2. Height along the smooth flow

Fix \(c\), and solve
\[
 \dot X_t=\beta_\epsilon(t,X_t,c),\qquad X_0=x_0.
\]
Let \(J_t=\det D_{x_0}X_t\). The classical flow identity is
\[
 J_t=\exp\!\left(\int_0^t
      \operatorname{div}_x\beta_\epsilon(s,X_s,c)\,ds\right)>0.
\]
Integrating SSI3 yields the exact equality
\[
 H_\epsilon(t,X_t,c)-H_\epsilon(0,x_0,c)
 =\int_0^t E_\epsilon[Th](s,X_s,c)\,ds
                                      +\epsilon\log J_t. \tag{SSI5}
\]
In particular, even if one separately pays the averaged native
transport/source term, the upper height debit
\(\epsilon(\log J_t)_+\) remains. Large compression is favorable for
this upper height bound; expansion has the adverse sign.

## SSI3. The endpoint parameter is monotone only in the scalar argument

In one spatial dimension, with \(x_0\) independent of \(c\),
\(S_t=\partial_cX_t\) obeys
\[
 \dot S_t=(\partial_x\beta_\epsilon)S_t+
                       (2B/\epsilon)\operatorname{Var}_\epsilon(v),
 \qquad S_0=0.
\]
Hence
\[
 S_t=J_t\int_0^t J_s^{-1}
                 (2B/\epsilon)\operatorname{Var}_\epsilon(v)\,ds
 \ge0.                                                  \tag{SSI6}
\]
It is strictly positive for positive time when the compact Gibbs
measure has nonzero variance along the path. Thus the smooth scalar
endpoint map is continuous and increasing in \(c\).
If its endpoint values straddle a target, the intermediate value
theorem supplies a preimage.

That topological statement does not bound the native height at the
preimage uniformly as \(\epsilon\downarrow0\). SSI5 still contains
\(\epsilon\log J_t\). SSI6 does not bound \(J_t\) by the endpoint
derivative without a lower bound on its integrated variance factor.
An arbitrarily small such factor is not excluded by mere
nonnegativity of the covariance or by continuity of the flow.

In higher dimensions SSI2 remains valid, but the matrix variational
flow contains noncommuting spatial Jacobians. No multidimensional
monotonicity or degree conclusion is inferred from the positive
semidefinite matrix in SSI2 alone.

## SSI4. Scope for FLR/CFE

The identities explain why replacing hard winners by a smooth Gibbs
average is not a free repair of the finite-height endpoint topology.
One must pay BOTH the original-row averaged collision/source term
in SSI4 and the expansion term in SSI5, uniformly along the
parameter choices used to cover a target. CFE's initial common-fiber
L1 bound does not itself provide either a later variance lower bound
or a later spatial Jacobian bound.

SSI makes no claim that these debts cannot be paid from the native
source. It supplies their exact form. In particular it does not
replace NET's selected hard-contact inequality by an unproved
inequality for arbitrary convexified or softened velocities.
