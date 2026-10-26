# A direct spread cutoff for full hard-stopped comparison laws

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: positive auxiliary candidate; independent review requested.
All stable orders 0<sigma<2 and every fixed scalar spatial projection.
This combines the audited MLS pointwise generator with a moment-paid
hard-killing interface. It avoids TWS's common-clock and all-time retained
law steps. The resulting high-density and concentration estimates still
do not establish arbitrary-small-set occupation or the target theorem.

## HKS1. Original independent-copy positive powers from MLS

The audited MLS lemma states that, for a sufficiently large structural N,
the original single-block generator satisfies

    L_ind log R_epsilon>=c lambda N R_epsilon^(-sigma),
    R_epsilon^2=epsilon^2+sum_i |V_i-Vbar|^2.          (HKS1.1)

Each block has an increment-even stable kernel with the same bounds; its
coefficients may depend on all current states and predictable history.
No simultaneous multi-block jumps are included. This is exactly the
generator of independent actual copies, with their current latent states
retained. MLS's finite bad-block count makes the bound uniform even when
nearly all spread is carried by one coordinate.

For 0<beta<sigma, convexity of exp gives, for every receiving configuration,

    R_epsilon(V+J)^beta-R_epsilon(V)^beta
       >=beta R_epsilon(V)^beta
                          [log R_epsilon(V+J)-log R_epsilon(V)].

Integrate centered pairs of jumps and use HKS1.1. The small-jump integrals
are finite at fixed epsilon and the large-jump beta moment is finite.
Thus

    L_ind[R_epsilon^beta-epsilon^beta]
                    >=c_beta lambda N R_epsilon^(beta-sigma). (HKS1.2)

This is a direct pointwise original-generator inequality. It needs no
convexity or concavity of a functional of the one-coordinate law and no
comparison with a simultaneous Gaussian-clock generator.

## HKS2. Actual velocity stopping and pressure

Consider any actual full-kernel comparison construction for which stopped
Dynkin is available, with the original stable bounds uniformly in its
approximation parameter. No limiting raw measurable martingale problem
is being assumed. Stop only at

    tau_R=inf{t:|V_t|>=R},       T<=1,

from bounded initial positions and interior initial velocities. Let mu_t
be the unconditional surviving law. An additional earlier spatial or
comparison stop only decreases the occupation ultimately estimated.

Fix a unit direction e and project x=e dot X, v=e dot V. Integrating the
perpendicular jump coordinates gives an even scalar kernel with stable
bounds c_(d,sigma)lambda,c_(d,sigma)Lambda, exactly as in TVB2. The full
state remains a latent source variable. All scalar test arguments below
use these pointwise projected bounds and do not assume a closed scalar
Markov process. The surviving scalar velocity support lies in [-R,R].

Choose the FDC/SVB exponent and write

    p_0<beta<min(1,sigma), p=1+beta,
    s_*=sigma-beta>0, h=s_*/p in (0,1).             (HKS2.1)

The inequality h<1 follows from the existing condition beta>sigma-1
when sigma>1, and is automatic for sigma<=1. For positive CFP spatial
smoothing f_l of mu_t, write m_l,pi_l for its mass and velocity posterior.
The same actual-law FDC pressure is

    integral_0^T integral m_l^2 D_p dxdt<=C_P,
    D_p=E_(pi_l^2)|V-W|^p.                          (HKS2.2)

Indeed use two independent full copies and stop at the minimum of their
velocity exits and T. Their surviving product is exactly the product of
the unconditional killed laws. FDC keeps the exit mark in its auxiliary
endpoint, whose beta moment is finite. Its stopped inverse-drift estimate
uses the full pre-stop kernels. The same proof applies to the projected
tests while retaining the full-state stopping events.

## HKS3. Cutoff entropy, endpoint, and original collision derivative

Let chi be a fixed smooth nondecreasing cutoff, zero up to one and one
from two onward. For H>=1 and

    1-h<gamma<=1,   zeta=2-gamma,

put

    F_H(m)=m^gamma chi(m/H),
    P_epsilon=R_epsilon^beta-epsilon^beta,
    J_epsilon=E_(pi_l^N)P_epsilon,
    E_epsilon=integral F_H(m_l)J_epsilon dx.

At fixed spatial mass the N-copy numerator differentiates in its N slots.
The original mass-preserving collision contribution is exactly
F_H E L_ind P_epsilon. At positive spatial smoothing each posterior slot
also samples its latent full source state. The frozen configuration still
meets HKS1.2. Therefore

    (E_epsilon)'_full collision>=c B_epsilon,
    B_epsilon=integral F_H(m_l)
                             E R_epsilon^(-s_*) dx.  (HKS3.1)

Since current velocities are bounded, P_epsilon<=R_N^beta<=C_N R^beta.
On the cutoff support m>=H>=1, gamma<=1 gives F_H<=m. Hence

    0<=E_epsilon(t)<=C_N R^beta.                   (HKS3.2)

This endpoint bound is uniform in l,H,epsilon and the approximation.
It is the reason to use gamma<=1 here. DCR's optimal choice lies in this
range, even though the earlier TWS optimization over global smoothed Lq
used a different mass degree.

## HKS4. Physical transport and hard killing

The exact CFP5 regularized identity, with the actual F_H derivative,
bounds physical transport by

    |T E_epsilon|
       <=(C/l)integral_(m_l>=H)m_l^gamma
                                    E|V-W|^(1+beta) dx.

The moment exponent matches p in HKS2.1. The cutoff derivative is bounded
by C m^gamma on its transition set H<=m<=2H. Thus

    integral_0^T |T E_epsilon|dt
                                   <=C/[l H^zeta].  (HKS4.1)

For clarity, the hard-killing term has a uniform bound despite the
possibly unbounded exit intensity near the boundary. The full original
forward equation of the surviving law has a positive exit measure as
its sink. This measure has mass at most one and finite beta moment:

    E[|V_tau_R|^beta; tau_R<=T]
      <=(3R)^beta+C T Lambda integral_(2R)^infinity
                                           r^(beta-1-sigma)dr.
                                                            (HKS4.2)

An exit jump of size at most 2R gives |V_tau_R|<=3R. Larger jumps are paid
by their compensator and beta<sigma. A boundary hitting value without an
overshooting jump equals R in norm and is included. The scalar projection
can only decrease this moment.

At a current measure f supported in [-R,R], with mass m and posterior pi,
the first variation in a receiving velocity u is

    D[F_H J_epsilon](f)[delta_u]
       =N(F_H/m)E_(pi^(N-1))P_epsilon(u,V_2,...,V_N)
                              +(F_H'-N F_H/m)J_epsilon.

It is zero for m<H. On m>=H>=1, one has F_H/m<=1 and |F_H'|<=C_gamma.
The sublinear power bound gives

    |D[F_H J_epsilon](f)[delta_u]|
                          <=C_(N,gamma)(R^beta+|u|^beta). (HKS4.3)

Spatial smoothing of the sink uses eta_l, whose integral is one, so
HKS4.2 pays the total integrated sink pairing, uniformly in l,H,epsilon.
At a time atom of a boundary removal, integrate the finite-change
derivative along that removed-mass segment; the velocities in the segment
remain in [-R,R], so HKS4.3 applies. Overshooting Poisson jump exits have
no deterministic-time atoms and are included through their finite-moment
source. This argument does not require a uniform pointwise exit rate.

For fixed l,H,epsilon the actual-measure chain rule can be obtained from
the explicit numerator
m_l^(gamma-N)chi(m_l/H) integral P_epsilon prod_i f_l(dv_i).
The cutoff removes small denominators. Its test has bounded small-jump
derivatives at epsilon>0, beta growth at infinity, and the latter is paid
by HKS4.2 and the full stable tail. The smoothed continuity equation and
the N-copy localized Dynkin identity give the displayed transport,
collision and exit terms. Spatial localization costs bounded pre-stop
velocities and bounded initial positions. No uniform velocity-density
derivatives are presumed.

## HKS5. High-density and concentration conclusions

Integrate HKS3.1 along the surviving law. HKS3.2 pays the terminal value,
the initial entropy is nonnegative, HKS4.1 pays transport, and HKS4.2--3
pay removal. Consequently

    integral_0^T B_epsilon dt<=C[1+1/(l H^zeta)].      (HKS5.1)

Finite-copy moment comparison gives E R_N^p<=C_N D_p. Jensen then gives
E R_epsilon^(-s_*)>=c_N(epsilon^p+D_p)^(-s_*/p). Let epsilon decrease
to zero and combine with the pressure HKS2.2. Minimizing over D_p yields

    integral_0^T integral_(m_l>=2H)m_l^q dxdt
                                  <=C[1+1/(l H^zeta)],
    q=[p gamma+2s_*]/(p+s_*)=2-zeta/(1+h)>1.         (HKS5.2)

Choose

    gamma=2/(2+h), q=zeta=2(1+h)/(2+h).

DCR's audited threshold calculation applies verbatim. Therefore, for
the full actual velocity-stopped projected law, its concentration

    A_l(t)=sup_a P(t<tau_R, |e dot X_t-a|<l)

satisfies

    |{t in [0,T]:A_l(t)>b}|
       <=C min{1,l^(q-1)b^(-q)},
    ||A_l||_(L^(q,infinity)(0,T))<=C l^alpha,
    alpha=(q-1)/q=(sigma-beta)/[2(1+sigma)].         (HKS5.3)

Any additional comparison stop inherits these inequalities by domination.
The constants are uniform over the actual approximation family, fixed
unit directions, and bounded initial phase points. The two-term spatial
thickening capacity in DCR5 follows for this law as well. There is no
retained-clock renewal step in this proof.

The source lemma is the already audited MLS result followed by a convex
scalar chain inequality. The new application is the density cutoff with
gamma<=1, which simultaneously pays the hard-killing first variation,
uniform endpoints, and the original physical transport via matched
fractional pressure. It still supplies a concentration/capacity estimate,
not arbitrary-spacetime-set uniform integrability or Holder regularity.
