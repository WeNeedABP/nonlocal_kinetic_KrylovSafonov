# Conserved-moment products retain the singular Monge--Ampere measure

Date: 2026-10-28. Author: /root.
Status: exact planar convex identities; no new source closure.

Let U be convex, C1 and W2,1 locally in coordinates (t,x). Write
r=Utt, p=Utx, rho=Uxx and the two conserved currents

    B0=(rho,-p),     B1=(-p,r).

Their distributional divergences vanish by commutation of derivatives.
All products below are locally integrable, because the first derivatives
of U are continuous and locally bounded, and its Hessian is locally L1.
With the Alexandrov Monge--Ampere measure convention used in EUT,

    div(Ut B0)=MA_U,       div(Ux B1)=MA_U,
    div(Ux B0)=0,          div(Ut B1)=0.                 (CMM1)

For smooth U the identities follow by direct differentiation: the two
first expressions are Utt Uxx-Utx²; the other two cancel. To pass to
C1 W2,1, convolve U on an interior buffered patch. Its gradients converge
uniformly, and its Hessians converge in L1 on compact sets. Hence all
four product currents converge in L1, and their divergences converge
in distributions. Convex Monge--Ampere measures converge weakly under
locally uniform convex convergence. This proves CMM1, including any
singular part of MA_U. No pointwise Hessian determinant is substituted
for the full Alexandrov measure.

One can check the first formula directly from bounded Sobolev products:

    div(Ut B0)=partial_tx(Ut Ux)
               -(1/2)partial_tt(Ux²)-(1/2)partial_xx(Ut²).

The factor and signs agree with the smooth determinant. This is also
why ordinary rank-one Hessian almost everywhere does NOT make these
moment-product divergences vanish: MA_U can remain singular and nonzero.

For the threshold Hamiltonian Hc=Ut+c Ux, the difference of physical
hinge currents is cB0-B1. Therefore

    div[Hc(cB0-B1)]
       =c MA_U-0+c² 0-c MA_U=0.                       (CMM2)

The singular Monge--Ampere contributions cancel in the DIFFERENCE of
the weighted hinge currents, exactly as PCD's equality of their two
chain defects. They do not supply an opposite sign or force either
individual defect to vanish. Adding all conserved moments to the
all-threshold positivity argument must retain these measure terms.
This calculation supplies no finite tangential Minty lift, curve-level
preservation, whole-graph exclusion or full kinetic Holder estimate.
