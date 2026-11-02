# Exact affine-tag covariance balance in the observed rank variables

Date: 2026-11-02. Author: `/root/direct_contact`.
The equations and square estimate were independently reconstructed
by `/root/signed_current` before this writeup.
Status: exact positive-observation identities. No limiting unweighted
tag flux or nonlinear entropy chain rule is claimed.

## ATC1. Actual label and observed variables

Use one fixed positive physical spatial observation of the actual
scalar martingale law. Let T>=0 be an actual history label whose
true predictable drifts satisfy

        b_T=ell-kappa T,
        b_(VT)=V(ell-kappa T),                     (ATC1)

with fixed finite ell,kappa. The second identity includes the actual
jump covariance. It holds for ASP and BCR because their selected
mark is even and their label update is mark independent, with their
respective source constants. It must not be imposed on an arbitrary
history tag.

Let the observed spatial density be rho>0, put q=1/rho, and use its
ordinary mass coordinate m. At its joint posterior define

 u=E V,     a=E T,     pi=rho Var(V),
 j=rho Cov(T,V),
 b=E[TV]=a u+q j,
 p_T=rho E[T(V-u)^2]>=0.                           (ATC2)

All quantities use the SAME observed posterior. Fixed-age label and
velocity moments justify the displayed balances locally; spatial
observation makes the physical x derivatives smooth. Time equations
may equivalently be read distributionally.

## ATC2. The closed identities retain one unresolved stress

The ordinary inverse-quantile and martingale moment balances give

       q_t=u_m,       u_t=-pi_m.                   (ATC3)

The tag cumulative and its first velocity moment give

       a_t+j_m=ell-kappa a,
       b_t+(u j+p_T)_m=ell u-kappa b.              (ATC4)

The flux in the second equation is exact:

 rho Cov(TV,V)=rho E[T(V-u)^2]+u rho Cov(T,V)
                         =p_T+u j.

Substitute b=a u+q j into ATC4 and use ATC3. The u j_m terms cancel,
while differentiating q j contributes u_m j in addition to the one
from (u j)_m. Thus

 q j_t+2 u_m j+pi a_m+partial_m(p_T-a pi)
                                      =-kappa q j. (ATC5)

Equivalently the two last spatial terms are (p_T)_m-a pi_m.
This sign and the factor TWO are part of the exact identity.
The injection ell cancels because its first velocity source is ell u.

For a bounded count-only Doob martingale label, ell=kappa=0 gives the
same homogeneous covariance equation. For ASP use ell=lambda/h and
kappa=1/h. For the normalized BCR label under its actual tilted law,
use ell=lambda/h and kappa=1/h+lambda. The factor 1/h follows
from its rate 2lambda and jump (1/h-T_pre)/2.

## ATC3. Positive tagged pressure pays a weighted square of the flux

Weighted Cauchy--Schwarz in the nonnegative posterior measure T dnu
implies

      [E T(V-u)]^2 <= a E[T(V-u)^2].

Consequently, with the quotient set to zero if a=0,

                   q j^2/a <=p_T.                 (ATC6)

If D is the PPA chart denominator, the averaged-tag pressure mass is

            sigma_T=(p_T+a pi)/(2D).

Therefore

              q j^2/(a D) <=2 sigma_T.             (ATC7)

This is a genuine weighted L2 control at positive observation. SCP's
actual source-clock bounds can pay its right side after chart
integration, with their exact fixed-age and source-window scope.
No negative inverse crossing-speed moment is inserted.

## ATC4. The limit that is still missing

ATC5 displays a stress p_T-a pi whose two positive pieces are both
paid by the averaged-tag pressure after division by D. It does not
turn pi a_m into j a_m. The latter is the flux term in the scalar
entropy balance for a, and its rough receiving derivative is not
bounded by ATC5 alone.

Likewise the square estimate degenerates where q tends to zero.
It controls q j^2/(aD), not j/D or the uncentered tagged secant.
Dividing by q or asserting strong convergence of the nonlinear flux
would therefore add an unproved premise. The displayed system is an
exact interface for a future compensated estimate, not that estimate.

Supporting versions: HLS root_history_label_weighted_stochastic_identity.md;
ASP/BCR for the actual drift constants; CTI and SCP for the positive
centered-tag pressure payment; PPA for the observed rank coordinates.

## ATC5. Normalization correction receipt

On 2026-11-02, the BCR application line in ATC2 was corrected from
ell=lambda to ell=lambda/h. For its stated label B_h=Z_h/G and reset
(B_pre+1/h)/2 at Q rate 2lambda, the exact drift is

       -B_h/h+2lambda(1/h-B_h)/2
                  =lambda/h-(1/h+lambda)B_h.

The original BCR formula a_h(kappa_h-B_h) is consistent, since
a_h kappa_h=lambda/h. The general ATC1--7 identities and the stress
cancellation are unchanged: the injection ell cancels exactly in
ATC5. The earlier frozen blob 8dcd2ae831b128470e1f46d800e37e4482601e64
contained this application typo; its algebraic audit does not certify
that old numerical specialization. HLS's corresponding explicit
drift display and audit are being corrected by their owners.
