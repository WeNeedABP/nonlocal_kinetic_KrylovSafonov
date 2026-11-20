# Intrinsic coefficient derivatives and a tagged Gaussian score bound

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **IGS34**, version 2. The exact first version is preserved at
`versions/mollification_intrinsic_gradient_and_tagged_score_633fe73.md`,
blob **633fe73f26857bf7469359df6eb11ee27b335b1b**. This version retains
the reviewer-identified delta and coercivity constants in I6.
Status: exact extension of WIP34 and an actual first-variation Gaussian
moment estimate. The coefficient baseline and the signed incoming
posterior are still retained.

Inputs: WIP34, `mollification_weighted_intrinsic_bridge_potential.md`,
blob **762507c03b4ff3628613fb9b3a39697ed9130a1c**, independently audited
in `challenge_audit_weighted_intrinsic_bridge_potential.md`, blob
**f7e46e5b933fada1ef232dee86adf041f929e923**; and the FULL BIE source,
blob **cdf8977e749d6fc6e3d6098fb72d64650c9360f6**. The potential extension
in I1 was derived independently by `/root/duality_bridge` as a cross-check.

## I1. Add the derivative energy without changing a physical face

Use WIP's normalized tilted Brownian path, J=I+(1-s)H, A=J-I and

    Z=(1-s)|b|^2+4log(h_s/h_0),
    dZ=K ds+xi.dW,
    K=||A||^2/(1-s)+|b|^2.

BIE's exact matrix Ito identity gives

    d||A||_F^2
      =[-2tr(A^2J)/(1-s)+||grad J||_F^2]ds
                      +2 sum_l (A:partial_l J)dW_l. (I1)

Choose a fixed c>2 Lambda_J, where J<=Lambda_J I, and define

    Zhat_s=||A_s||^2-||A_0||^2+c Z_s,
    Khat_s=||grad J_s||^2
          +[c||A_s||^2-2tr(A_s^2J_s)]/(1-s)
          +c|b_s|^2.                                (I2)

Then

    dZhat=Khat ds+xihat.dW,
    Khat>=||grad J||^2+(c-2Lambda_J)||A||^2/(1-s)
                                      +c|b|^2.       (I3)

Here A and J commute, since J=I+A, so the trace estimate in I3 has
the stated sign. Uniform boundedness of A and WIP's Z shows that
Zhat is uniformly bounded and Zhat_0=0. Its martingale coefficient

    xihat_l=2 A:partial_l J+c xi_l

satisfies the pathwise bound

    |xihat|^2<=C Khat.                               (I4)

Indeed the first term is at most `4||A||^2||grad J||^2`, and the
second is controlled by c^2|b|^2 using WIP's bound on xi. Constants
depend only on the original fixed tilt bounds and the chosen c.

Thus every step P4--P17 of WIP applies with Zhat,Khat,xihat in place
of Z,K,xi and the corresponding structural constants. In particular
the actual feature

    gtilde_i=U_i^(-p) exp[epsilon q/(q+c0) Zhat_s]    (I5)

has both ORIGINAL physical mark faces, an observed original-source
reserve, and the additional ACTUAL posterior-weighted reserve

    delta epsilon q/(q+c0) sum_i int Ttilde_i(y)
       E[gtilde_i (||grad J||^2
                   +(c-2Lambda_J)||J-I||^2/(1-s)+c|b|^2)
                                           K_observer(y-V_s)]dy.
                                                               (I6)

Here delta is the fixed source-retention parameter of WIP P9--11.
Equivalently I6 is at least `c_intr delta epsilon` times the same
weighted sum with all three coefficients one, where
`c_intr=min(1,c-2Lambda_J,c)>0`. These constants are retained in any
use that attempts to absorb a signed coefficient term.

The added adverse term still has scalar weight
`epsilon Q c0/(q+c0)^2`; WIP's bounded-multiplicity physical Gaussian
action payment is unchanged. This is a weighted derivative estimate
on the actual output source, not an informal insertion of Ttilde into
the old unweighted BIE7 estimate.

## I2. A tagged Gaussian score moment keeps its intrinsic square

This second lemma is independent of the particular bridge. Let one
common positive Gaussian observer have covariance Sigma, velocity
embedding D, kernel K(y-z), and projected score

    Xi(y,z)=D^T Sigma^(-1)(y-z),
    kappa=tr(D^T Sigma^(-1)D).

Let nonnegative colour populations have latent weights g_i and output
densities n_i, e=sqrt(n0n1), T_i=e/(2n_i), and

    d(y)=D^T grad_y log(n1/n0).

Let a_i be ANY nonnegative latent weight independent of the output y.
It may depend on the actual source history, current row, auxiliary
bridge state and the retained clock. Define

    M_a=sum_i int T_i(y) E[g_i a_i K(y-Z_i)]dy,
    R_a=sum_i int T_i(y) E[g_i a_i |Xi(y,Z_i)|^2 K(y-Z_i)]dy,
    F_a=sum_i int T_i(y)|d(y)|^2 E[g_i a_i K(y-Z_i)]dy.

Whenever these pairings are finite, or by the corresponding localized
nonnegative limit,

    R_a<=2 kappa M_a+F_a/4.                          (I7)

To prove it, note `D^2 K=(|Xi|^2-kappa)K`, where D^2 is the projected
Laplacian. Gaussian integration by parts gives exactly

    R_a=kappa M_a+
             sum_i int DT_i.E[g_i a_i Xi K]dy.       (I8)

The input a_i has NO output derivative. Since
`DT_0=T_0 d/2` and `DT_1=-T_1 d/2`, Cauchy--Schwarz yields

    R_a<=kappa M_a+(1/2)sqrt(R_a F_a).

Using `(1/2)sqrt(RF)<=R/2+F/8` proves I7. Start with a cutoff and
positive capped populations, then remove cutoffs when the displayed
right side is finite. Alternatively retain the exact localized
boundary terms until that finiteness has been established.

For a_i=1 the stronger exact identity

    R_1=kappa E+I/4,   I=int e|d|^2,                 (I9)

also follows by using the output-score means in I8. Indeed M_1=E and
the current sum is `(1/4)int e d.(ell_1-ell_0)=I/4`, with
`ell_i=D log n_i`. The inequalities in I7 are useful precisely when
a_i is an arbitrary intrinsic tag and cannot be differentiated as a
function of output.

## I3. Application to the intrinsic coefficient square

Choose the actual tagged weight `a_i=||J_s-I||^2` under the source in
I6. Then I7 retains

    kappa sum_i int Ttilde_i E[gtilde_i||J-I||^2 K]

instead of replacing it by a raw kappa Etilde. Since the mirror
leverage is proportional to 1/[b(q+c0)], its Q multiple has exactly
the square-discrepancy weight already paid by I6:

    Q/(q+c0)||J-I||^2
                   =[q/(q+c0)]||J-I||^2/(1-s).     (I10)

The remaining F_a in I7 is bounded by the actual output Fisher I
times the structural bound on ||J-I||^2. It is not a new unweighted
source or an independently sampled colour posterior.

This tagged moment estimate is useful when integration by parts
inside a Gaussian-tilt row produces a factor involving its current
Gaussian score. It avoids both a risk-log replacement and erasure of
the intrinsic square. A full application must still retain all other
terms of that integration by parts, including derivatives of the
height, derivatives of J and the actual incoming-velocity posterior.

Nothing here controls the frozen arbitrary scalar theta_j/Q, its
spatial dependence, or a generic full phase density. The next intended
use is a signed estimate of the residual matrix covariance using I6
and I7, with the original finite Gaussian source action paying only
the exact bounded-multiplicity debit identified in WIP.
