# Pure-color cones and a power-potential all-jet obstruction

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **PCJ27**, version 1.
Status: complete proposed static auxiliary obstruction; independent audit
requested. This is neither an integrated native-current obstruction nor a
counterexample to the exact target.

SFF27 repairs a fine boundary for the unscaled BPF matrix potential. It
does not prove that this potential pays the interior current. The following
all-jet test separates those two issues. The witness is realizable at one
point of positive same-prior Gaussian mixtures, with fixed coefficient
bounds and Gaussian covariance. No arbitrary formal density jet is needed.

## 1. General convexity obstruction on the two-color cone

For scalar labels let C be the closed convex cone of states

    z=(P_0,P_1,N_0,N_1), P_i>=0,
                 lambda P_i<=N_i<=Lambda P_i.

The matrix version uses the corresponding positive matrix inequalities.
Every state is the sum z=z^(0)+z^(1) of its two pure-color states.
Consequently, if a continuous convex function Q_0 on C is nonnegative and
vanishes on BOTH pure-color cones, then Q_0 is identically zero: by
convexity,

    Q_0(z)<= [Q_0(2z^(0))+Q_0(2z^(1))]/2=0.          (PCJ1)

Homogeneity is not needed for this argument; vanishing along the entire
pure-color cones is the relevant boundary condition.

Here is the exact implication for a common auxiliary sufficient criterion.
Suppose Q_epsilon is C^2 on the interior of C and converges locally
uniformly, including the pure-color boundary, to a continuous Q_0.
Suppose an ALL-JET de Bruijn payment asserts

    Hess Q_epsilon(z)[xi,xi]>=J_epsilon(z,xi)         (PCJ2)

for every interior z and every tangent vector xi, where on each compact
interior set |J_epsilon(z,xi)|<=C_K epsilon |xi|^2.
Then Hess Q_epsilon>=-C_K epsilon Id in the distributional sense on that
set. Passing to the locally uniform limit shows Q_0 is convex in the
interior, and continuity extends convexity to C. If Q_0 also satisfies
PCJ1's positivity and pure-color boundary conditions, it must vanish.

The density-power polarization current below is O(epsilon) on fixed
compact jets. Thus a nonzero order-one leading conditional-variance
potential cannot satisfy PCJ2 by itself. One must retain a cancellation,
an additional term of nonvanishing order, a restricted class of jets, or
a different potential. This is a statement about the all-jet sufficient
criterion. Integrated identities can use spatial cancellations, and actual
native histories can impose restrictions absent from PCJ2.

## 2. Exact density-power current and BPF potential

Take fixed scalars 0<lambda<=a_0<a_1<=Lambda and 0<=theta<lambda.
Let p=1+epsilon, 0<epsilon<1. For a positive observed pair put

    P=P_0+P_1, u=P_1/P, U=u(1-u),
    N_i=a_i P_i, A=(1-u)a_0+u a_1, Delta=a_1-a_0>0,
    R_p=P^p-P_0^p-P_1^p.

In this section R_p denotes the density integrand; the integrated risk is
its integral. The physical local flux is partial_y^2 N_i and the
backward copy is theta partial_y^2 P_i. After the usual integrations by
parts, the copy-minus-physical density-power current integrand is

    J_p=p(p-1)[P^(p-2) P'(N'-theta P')
                 -sum_i P_i^(p-2)P_i'(N_i'-theta P_i')].       (PCJ3)

This follows directly by differentiating the two-variable function
R_p(P_0,P_1). No derivative of a_i is present in this example.

For M>=max(a_0,a_1), BPF's nonnegative corrected potential is

    Q_p=sum_i P_i^p a_i^2-P^p A^2+M^2 R_p
        =P^p q_p(u),
    q_p(u)=M^2-A^2+(a_0^2-M^2)(1-u)^p
                              +(a_1^2-M^2)u^p.       (PCJ4)

For an affine variation of the FOUR linear numerators, restricted to
N_i=a_i P_i, write g=P'/P and u'=(P_1'-uP')/P. Its exact Hessian is

    Hess Q_p[z',z']/P^p
       =p(p-1)q_p g^2+2(p-1)q_p' g u'+q_p''(u')^2,   (PCJ5)
    q_p''=-2Delta^2+p(p-1)[(a_0^2-M^2)(1-u)^(p-2)
                              +(a_1^2-M^2)u^(p-2)].  (PCJ6)

The factor p-1 in the mixed term in PCJ5 accounts for the second
derivative u''=-2g u' along a linear numerator variation. Omitting that
term would confuse nonlinear posterior coordinates with linear heat
coordinates.

At epsilon=0, q_1=U Delta^2. Its second derivative along the pure mixing
line is -2Delta^2. This is PCJ1's elementary failure of convexity for a
nonzero conditional-variance potential.

## 3. A fixed-covariance Gaussian-realizable adverse jet

At the tested observation point choose

    u=1/2, u'=1, g=-epsilon^(-1/2).                 (PCJ7)

Then PCJ5--6 give

    Hess Q_p[z',z']/P^p -> Delta^2/4-2Delta^2
                              =-7Delta^2/4<0.      (PCJ8)

Indeed q_p(1/2)->Delta^2/4, q_p'(1/2)->0, and
q_p''(1/2)->-2Delta^2. The mixed contribution is O(sqrt(epsilon))
times q_p'(1/2), hence vanishes. This remains true for any fixed M.

Put A_*=(a_0+a_1)/2 and k_p=2^(2-p). At the same jet PCJ3 is exactly

    J_p/P^p=p epsilon[(A_*-theta)(1-k_p/2)g^2
                       +Delta(1-k_p)g-2k_p(A_*-theta)].       (PCJ9)

Since k_p=2-2epsilon log 2+O(epsilon^2), insertion of PCJ7 yields

    J_p/P^p=Delta sqrt(epsilon)+O(epsilon)>0,       (PCJ10)
    R_p/P^p=1-2^(-epsilon)
                        =epsilon log 2+O(epsilon^2).         (PCJ11)

The signs are strict for sufficiently small epsilon at EACH fixed
nonzero contrast Delta. In particular, for every finite constant C and
ANY nonnegative multiplier c_epsilon, the pointwise proposed payment

    J_p <= c_epsilon Hess Q_p[z',z']+C kappa R_p    (PCJ12)

fails at these jets when epsilon is small; here kappa=1 is fixed. The
first term on its right is nonpositive, whereas J_p/R_p tends to
infinity like Delta/(sqrt(epsilon) log 2). This is stronger than merely
showing that one fixed multiplier is badly scaled.

For exact Gaussian realization, use unit variance, observe y=0, and
put one latent atom of color i at

    m_0=g-2, m_1=g+2,
    w_i=exp(m_i^2/2)/[exp(m_0^2/2)+exp(m_1^2/2)].    (PCJ13)

These are positive masses summing to one. With the standard Gaussian
phi, P_i(y)=w_i phi(y-m_i), and label a_i at the same atom,
N_i=a_iP_i. At zero P_0=P_1>0, their log scores are m_i, and therefore
u=1/2, u'=(m_1-m_0)/4=1, g=(m_0+m_1)/2. The observation covariance
and its leverage are both exactly one. The common density at the
observation point is very small; all compared terms contain the same
P^p factor, and this does not affect PCJ8--12.

The color masses of PCJ13 can be unbalanced. If balanced total masses
are desired for this STATIC local test, scale both existing masses by
one half and add each color's missing mass, separately, at sufficiently
remote atoms. Their Gaussian densities and first derivatives at zero
can be made arbitrarily small. The strict signs in PCJ8 and PCJ10,
and any prescribed strict violation of PCJ12, persist by continuity.
This optional addition does not make the example a native trajectory.

## 4. What this establishes, and what it does not

The distinction between a pointwise heat Hessian and an integrated heat
derivative is essential. PCJ12 is refuted as an ALL-JET integrand
inequality even within actual same-prior Gaussian mixtures. It does NOT
refute an integrated inequality that uses other spatial terms, receiving
currents, changing-label contributions, or restrictions from the actual
kinetic chronology. A bad jet at one observation point is not an
integrated counterexample.

SFF27's fine-face conclusion is unchanged: the actual unscaled Q_p/p-1
fine boundary can vanish on its declared selected-width family. PCJ
shows why that fact alone cannot certify a simple BPF interior Hessian
payment. The target theorem remains unresolved, as does any complete
integrated signed current that would use the newly available fine face.

## 5. Provenance and reproducibility

- BPF, `research/2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`: exact Q_p,
  its nonzero leading conditional variance, and the separate score issue.
- SFF27, `alternative_unkilled_selected_gaussian_power_fine_face.md`,
  blob `320742338a112dfbad318460c9729acc6d46aacc`: the newly proved
  original-law selected normalized fine boundary.
- BSC27, `alternative_coefficient_bit_score_gaussian_overlap_countertest.md`,
  blob `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f`: a DIFFERENT,
  integrated Brier-potential countertest. Its conclusion is not used
  to infer the pointwise statement proved here.

`code/root_power_potential_jet_check.py` reconstructs the two Hessian
formulas symbolically and records the normalized witness at fixed
(a_0,a_1,theta,M)=(1,2,1/8,2). This is supporting arithmetic; the
proof is the exact identities and asymptotics above.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
