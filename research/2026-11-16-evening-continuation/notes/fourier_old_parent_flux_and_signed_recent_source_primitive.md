# The old-parent flux and an exact signed primitive for the recent source

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **OPJ26**, version 1.
Status: exact auxiliary reduction; independent audit required.
The old-parent transport current is not bounded with the needed sign.

JRT pays the actual recent physical-plus-copy current. It does not pay
the source. This note states exactly what survives if the recent width
is sent to zero: fresh physical collision cancels against the source,
and the actual OLD parent's spatial flux remains. A finite-h identity
and a signed small primitive are retained, so no derivative or source
sign is inferred from closeness of the two risks.

## 1. Same actual parents and joint periodic observation

Keep JRT's normalized original birth fiber, its immutable color I,
ordinary actual natural law mu_(i,c), and literal product source

    B_(i,c)(dx,dv)=m_(i,c)(dx)eta(v)dv,
    m_(i,c)=(pi_x)#mu_(i,c).

Let p denote the OLD parent's velocity and v the independently drawn
fresh receiver velocity. Both are kept in the following exact coupling:

    mu_(i,c)(dx,dp) eta(v)dv Law(S_tau^cp,W_tau^cp),
    c=L-tau,
    O=(x+tau v+W_tau^cp) modulo 2R Z^d,
    Psi=psi(v+S_tau^cp).                                (OPJ1)

R>=1 is fixed along the characteristic. All variables have the same
meaning and full tails as in JCF/JMK/JRT. In particular the copied
feature uses the NEW receiver v, not the OLD parent p. The full actual
law of the parent remains in mu; no reference propagation is inserted.

Let N_i be the source's matrix output densities, Z their OWN symmetric
Bayes predictor, and r_B its integrated risk. On a positive copy floor,
JMK provides global smooth periodic predictors and positive matrix
floors. The uniform ordinary and product first velocity moments ensure
the transport expectations below are finite.

## 2. Exact product-risk ledger

The old spatial parent marginals satisfy the distributional continuity
equations

    partial_c m_i+div_x j_i=0,
    j_i(c,dx)=int p mu_(i,c)(dx,dp).                    (OPJ2)

There is no collision term in this projection, because a physical
velocity jump does not move x. Formula OPJ2 is an identity of the
actual colored law, not a closed equation with a prescribed velocity.

Write e_i=(iI_n-Z(O))Psi. Along the reversed physical time c=L-tau,
the old parent contributes output velocity -p, while the explicit
focal factor tau v contributes +v. The copy changes feature and output
by the same covariant jump as in JCF. Symmetric stationarity removes
the derivative of Z and the copy's linear term. Consequently

    BOX:
    r_B'=T_parent+C_B,

    T_parent=2 E_(OPJ1) e_I dot [((p-v) dot grad_y)Z(O)]Psi,

    C_B=E_(B,copy) int A0 ell(w)|Delta_w Z(O)Psi|^2nu(dw).
                                                               (OPJ3)

Signs can be checked directly: the derivative of the loss with respect
to the output is -2 e_i dot (grad Z)Psi, multiplied by v-p. The old
parent's jumps do not directly change the OPJ1 test, which depends on
that parent only through x and I. The fresh v is independently
redrawn at each source time; it is not physically propagated in this
product ledger. This explains the absence of a fresh L_Q term.

At positive floors, OPJ2 paired with the smooth periodic source kernel
justifies OPJ3 for arbitrary spatial measures m_i and finite vector
measures j_i. The matrix envelope is legitimate by the positive floor
and its bounded inverse on the fixed torus. No differentiability of
the physical row or of m_i is assumed.

## 3. The product copy is risk-sized, with all marks retained

The exact covariant identity for N_i is JCF8:

    T_w^T N_i(y+tau w)T_w
       =int m_i(dx)eta(v+w)dv E_copy[
          G(v+S_tau^cp); x+tau v+W_tau^cp modulo 2R in dy]/dy.

Therefore the covariant output copy generator applied to N_i is
exactly the same expression with eta(v+w)-eta(v) integrated against
A0 ell(w)nu(dw). The complete Student estimate is

    |L_(A0 ell) eta(v)|<=C A0 eta(v).

Its small-mark part follows from bounded relative second derivatives,
and the full large part from eta*eta<=C eta and ell(w)nu(dw)<=C eta(w)dw
outside the unit ball. Nothing is restricted to a small receiving ball.

The finite-jump symmetric-predictor identity and self-adjointness of
the covariant translation group on the torus give

    C_B=sum_i int Tr[(iI_n-Z)^2 L_copy^cov N_i].

This is TCM's exact product-copy argument, with the joint copy variables
retained in the latent measure. The relative eta reweighting is the
same. Hence

    0<=C_B<=C A0 r_B.                                  (OPJ4)

In particular the remaining difficulty in OPJ3 is the actual old-parent
transport current T_parent, not a hidden large-copy-tail term.

## 4. Exact finite-h source identity

Let r_nu be the actual seeded recent risk at its OWN current predictor
W. Put

    e_h(tau)=r_nu(tau)-r_B(tau).

JRT7--8 and bounded-loss Lipschitz continuity of the optimized risk give

    |e_h(tau)|<=C h R^d tau^(-kappa_0-1),
    kappa_0=(1+1/sigma)d.                              (OPJ5)

This estimate does not bound e_h' and gives no sign to that derivative.
The exact recent ledger and OPJ3 imply, at every fixed h>0,

    BOX:
    S_I=T_parent+C_B-[H_Q^nu(W)+C_cov^nu(W)]+e_h',

    S_I=h^(-1)[r_nu-E_(B,copy)|(I I_n-W(O))Psi|^2].      (OPJ6)

Thus the source is still evaluated at the original old parent, literal
receiver and SAME current predictor W. OPJ6 is an identity, not a
replacement of W by Z inside that source.

For a compactly supported C^1 test chi on a fixed positive-floor tau
interval, it equivalently states

    int chi S_I
      =int chi[T_parent+C_B-H_Q^nu(W)-C_cov^nu(W)]
                          -int chi' e_h,               (OPJ7)

with

    |int chi' e_h|
       <=C h R^d tau_min^(-kappa_0-1)||chi'||_(L1).

For tests not vanishing at the endpoints, retain the usual boundary
term [chi e_h] there, with the same pointwise bound OPJ5. This is the
precise signed-small-primitive form; it is not a small total variation
bound on S_I or on e_h'.

## 5. Interpretation and remaining obligation

If h R^d tau_min^(-kappa_0-1) tends to zero in a specified native
schedule, the recent and product risks agree at the declared faces and
in the tested weak sense above. The full physical-plus-copy current
in the recent ledger then cancels against its opposite term inside
the source representation OPJ6. It cannot be counted once more as a
free negative term in the product ledger.

The actual source-only limit is OPJ3. Its conditional old-parent mean
velocity may depend on x, color and the retained history. It is not
the fresh eta mean and is not replaced by zero. Bounded output scores
alone do not assign a sign to T_parent.

A further argument must control this SAME actual parent transport
current, or an exactly equivalent finite-h source/physical combination,
on the native near-bit/future-harmonic family. The present identities
make that obligation concrete; they do not establish it or refute the
unrestricted Holder target.

## 6. Provenance

- HVR, `../../2026-11-13-continuation/notes/harmonic_variance_reduction_and_product_reset_commutator.md`,
  `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`, already identifies the actual
  reset commutator (A^*Pi-Pi A^*)mu and its old-parent spatial flux.
  OPJ is its explicit risk ledger in the new joint periodic frame,
  with a quantitative finite-h signed primitive; it is not discovery
  of the old-parent obstruction.
- TCM26, `692bc2ad4ff78ef45445ee8c54dc2b738383fdbf`, supplies the full
  product covariant copy mechanism used in Section 3.
- JCF26, `64d15cf226b12ea10331715bfab5b208c74e2a50`;
  JMK26, `f3a922b215c404ab35fd4a441ea00b07f0941200`;
  JRT26, `33780b0a3c5b54bbbcc4791c4c025e6e72add68e`.

Root independently flagged the need to keep the finite-h identity or
the signed-small-primitive correction before passing to the product
formulation. That caution is implemented in OPJ5--7.
