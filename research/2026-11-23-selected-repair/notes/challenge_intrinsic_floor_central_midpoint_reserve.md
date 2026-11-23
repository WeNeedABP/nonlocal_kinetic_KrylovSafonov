# The intrinsic floor preserves the central midpoint reserve

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **CFM37**.
Status: exact central-branch identity and source-independent-row
nonnegativity. No complete receiving/copy estimate is asserted.

Read CME37, exact `d458ad0ce564e2c267169a5cfdb11c69d06f2ce0`,
with independent audit `a2f7463a7efc3616e4fbd3045f603193b4abd57a`;
RFL37 v2, exact `2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`,
audited at `499dd302c3f638b0bd07a35ee587777856ead0ec`; and
the PNS/FPC full-current sources recorded in those notes.

## 1. The exact same-prior decomposition

Use RFL's unweighted base P=Kmu, a_i=K(u_i^k mu), rho_i=a_i/P,
e>0, 0<p<1, k>1, kp>=1. Put R_i=rho_i+e and

    T_i=p R_i^(p-1),
    T_*=sum_i[(rho_i+e)^p-e^p-p rho_i(rho_i+e)^(p-1)],
    T_b=(1-p)sum_i R_i^p-2e^p.

Then, exactly,

    T_*=T_b+e sum_i T_i.                                  (F1)

Let phi_i=K^*T_i, phi_b=K^*T_b. The intrinsic eP contribution
is the SAME original source prior, not a second physical law.
The constant subtraction -2e^p has zero kernel current.

## 2. Complete central algebra before observation transfer

At an active source, the central branch means that the two true
normalized receivers have sum two. Its colored lower minimum,
after relaxing only the individual upper caps, is exactly CME's
2u_i^k[M_k(phi_i^+,phi_i^-)-phi_i]. Retain the passive base
increment, and use F1. The complete central lower expression is

    delta_h^2 phi_b
       +sum_i{e delta_h^2 phi_i
                 +2u_i^k[M_k(phi_i^+,phi_i^-)-phi_i]}

    =delta_h^2 phi_b
       +sum_i 2(u_i^k+e)[M_k(phi_i^+,phi_i^-)-phi_i]
       +e sum_i[phi_i^++phi_i^--2M_k(phi_i^+,phi_i^-)].      (F2)

The last line is nonnegative, because every power mean of
negative order is bounded above by the arithmetic mean. This
line is an ADDITIONAL reserve. It has not been spent twice.
Inactive colors have u_i^k=0 and zero tangent; their actual
receiving births remain nonnegative and can be dropped before F2.

The first two terms of the right side are precisely the central
unfloored algebra for the effective source slots u_i^k+e, with
base Euler (1-p)sum R_i^p. No living field has been replaced:
F2 is an identity for its literal floor contribution.

## 3. Positive observed midpoint and full-mark scope

For a source-independent even row q(w), apply CME's concavity
of M_k under the original Gaussian, then integrate the effective
source weight u_i^k+e. Its output slot is a_i+eP=P R_i.
Thus the first two terms in F2 are bounded below by the sum of

    Q_(i,e)=2P{(1-p)(A_i-B_i)+D_p(R_i,B_i^(1/p))}>=0,
    A_i=(R_i^+^p+R_i^-^p)/2,
    B_i=[(R_i^+^b+R_i^-^b)/2]^(p/b),
    b=(1-p)/(k-1)<=p,                                     (F3)

with D_p the same nonnegative concave-power tangent defect as
in CME. All ratios R_i are strictly positive, including when a
colored source slot has zero mass. No inverse rare-slot bound
is needed for F3.

For fixed p,e and positive covariance, all Euler tests here are
bounded. Gaussian backprojections have bounded first two
derivatives. The central expression is O(|w|^2) at zero and
bounded at infinity, with constants allowed to depend on p,e.
Consequently the WHOLE stable integral of the central lower
expression is well defined and nonnegative in this scope.
This passage uses the combined F2 expression; it does not spend
an infinite frozen positive reserve by subtraction.

## 4. Remaining restrictions

F2 is a central-branch statement. The full source-completed
scalar still permits mean-changing branches, and the true cap
and delta J reserve must control those before F2 can be invoked
for an actual history. A source-dependent row still gives
different observed weighted coefficient arrays, exactly as in
CME. The positive midpoint and floor reserve have not yet been
compared to the literal whole capped covariance copy, which
changes the actual posterior decision. Bounded Euler tests and
full-mark integrability do not supply that missing inequality.
