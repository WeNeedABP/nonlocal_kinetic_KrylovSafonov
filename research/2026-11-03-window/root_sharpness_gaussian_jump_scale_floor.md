# The squared-jump Gaussian floor is optimal for unrestricted coarse phase density

Date: 3 November 2026. Author: /root.
Status: new auxiliary sharpness theorem in scalar position and velocity;
independent audit requested. This is NOT a counterexample to the backward
Holder target. It concerns the positive-copy floor of CGL's bounded-jump
phase occupation theorem.

## GSF1. Exact statement and order of quantifiers

Fix 0<sigma<2, 0<lambda<Lambda, 0<t0<T<infinity, and a compact Gaussian
amplitude interval 0<a_-<a_+<infinity. Fix ONE smooth compactly supported
phase probability density f0 on R^2. Let h(epsilon)>0 be ANY function with

    h(epsilon)/epsilon^2 ->0 as epsilon ->0.                    (GSF1)

There are epsilon_N decreasing to zero and time-independent, position-
independent, even normalized bounded-jump rows

    K_N(v,v+w)=epsilon_N^(sigma-2) 1_(|w|<=epsilon_N)
                    k_N(v,w)|w|^(-1-sigma),
    lambda<=k_N<=Lambda,                                      (GSF2)

whose actual conservative kinetic laws P_N start from that same f0.
Write h_N=h(epsilon_N),

    Sigma_h=[[h^3/3,-h^2/2],[-h^2/2,h]],
    g_(a Sigma_h)=density of N(0,2a Sigma_h),
    rho_N^a(t,.)=Law_PN(X_t,V_t)*g_(a Sigma_(h_N)).

There are a FIXED compact phase box B and sets F_N contained in B with

    |F_N| ->0,
    inf_(t0<=t<=T, a_-<=a<=a_+) integral_(F_N)rho_N^a(t,z)dz>=1/2
                                                  for large N. (GSF3)

In particular for every p>1 the corresponding Gaussian-observed phase
occupation Lp integrals on any nontrivial buffered time interval diverge.
The usual CGL interval [0,T-h_N] contains such a fixed interval for large
N. No replacement of the CGL floor by h(epsilon)=o(epsilon^2) can provide
a uniform superlinear phase-density bound on this unrestricted class,
even with fixed smooth initial data and their fixed norms.

CGL itself applies at h>=C_*epsilon^2 and is not contradicted. This
sharpness result concerns order, not the optimal numerical constant C_*.

## GSF2. A fixed finite cell cutoff retains IM's concentration mechanism

Fix once and for all R0>4pi, and put b=1/R0. On the circle of period 2pi
consider the real-increment cell generator with row

    J_N(u,u+w)=1_(|w|<=R0)
       [a0+eta sum_(j=1)^N 1_(1/n_j<=|w|<2/n_j) cos(n_j u)]
                                  |w|^(-1-sigma),
    a0=(lambda+Lambda)/2, eta=(Lambda-lambda)/2.          (GSF4)

The selected integer frequencies are separated by n_(j+1)>2n_j. All
shells lie below 2 and are disjoint; the coefficient is in [lambda,Lambda].
The finite cell cutoff is fixed, independent of N. This is the only
change from the inherited IM construction, and its proof is checked next.

Let

    psi_R0(k)=integral_(|w|<=R0)(1-cos(kw))|w|^(-1-sigma)dw.

The missing tail is bounded uniformly in integer k, so

    psi_R0(k)=c_sigma |k|^sigma+O_(sigma,R0)(1).            (GSF5)

It is strictly positive at every nonzero integer k. The small-jump
additive construction plus finite Poisson proposals therefore gives an
actual Feller circle process for each finite list. The unmodified real
increment interval [2pi,4pi] lies inside the cutoff and contains a
constant uniform-destination reset at rate

    gamma=2pi a0(4pi)^(-1-sigma)>0.                       (GSF6)

Subtracting that finite channel leaves a nonnegative remainder. One can
couple reset destinations and all subsequent noises. Its invariant
probability pi_N is unique, and its total-variation mixing from EVERY
initial circle probability nu satisfies

    TV(nu P_s^N,pi_N)<=exp(-gamma s).                     (GSF7)

The remainder after this bookkeeping split need not be even; the full
unchanged row is even. The reset lies above the constant smallest-mark
cutoff, so this is an ordinary finite-jump decomposition of the actual
process, with no silently changed truncation drift.

For completeness, all remaining steps of IM's finite-shell proof survive:

1. The stationary Fourier equation has a0 psi_R0(k) in place of
   a0 c_sigma |k|^sigma. Since psi_R0(k)>=c|k|^sigma for large |k|,
   bounded finite-shell multipliers still bootstrap the invariant
   Fourier coefficients to faster-than-any-power decay. Thus pi_N has
   a smooth density. The Fejer-core and bounded-perturbation arguments
   characterize invariant measures exactly as in IM Section 2.
2. Adding a shell at frequency n changes each FIXED old Fourier equation
   by O(k^2 n^(sigma-2)), which tends to zero.
3. At frequency k+l n, divide the stationary equation by n^sigma.
   Equation GSF5 tends to c_sigma |l|^sigma. Every fixed old shell
   multiplier divided by n^sigma vanishes. The new shell multiplier
   tends to the SAME q(l) from IM. Hence the lifted invariant law
   (u,n u mod 2pi) tends to pi_old tensor pi_micro, where pi_micro is
   the SAME full-stable one-shell invariant probability used in IM.
4. Its observable psi(u)=-cos u has the same strictly positive bias
   m=integral psi d pi_micro>0. For each final N choose the finite list
   successively using the finite first/second-moment conditions of IM2,
   with tolerance N^(-2). The same second-moment calculation gives

       H(E_N)<=2/(m^2 N),
       pi_N(E_N)>=1-36/(m^2 N),
       E_N={N^(-1)sum_j[-cos(n_j u)]>m/2}.              (GSF8)

Here H is normalized circle Haar measure. The frequency list may depend
on final N; no infinite-list or quantitative-frequency assertion is used.

The open set E_N has a compact subset C_N with

    pi_N(C_N)>=1-40/(m^2 N),
    d_N=dist_circle(C_N,E_N^c)>0.                       (GSF9)

Regularity of the finite smooth probability gives this choice. Reduce
d_N to at most one if necessary. All objects in GSF4--9 are chosen BEFORE
epsilon_N. This order is essential; no uniform buffer is claimed.

## GSF3. Physical scaling preserves the exact normalized row bounds

For a temporarily free epsilon>0 set the physical velocity period to

    ell=b epsilon.

Use the cell coefficient from GSF4 at (v/ell,w/ell) and truncate physical
marks at epsilon. Explicitly,

    K_(N,epsilon)(v,v+w)=epsilon^(sigma-2) 1_(|w|<=epsilon)
       [a0+eta sum_(j=1)^N
          1_(ell/n_j<=|w|<2ell/n_j) cos(n_j v/ell)]
                                             |w|^(-1-sigma).   (GSF10)

This is exactly GSF2. Under u=v/ell, its circle generator is the cell
generator GSF4 multiplied by

    epsilon^(sigma-2)ell^(-sigma)=b^(-sigma)epsilon^(-2).

Its uniform reset mixing at every physical time t>=t0 is therefore

    TV(Law(V_t modulo 2pi ell), ell_*pi_N)
                    <=exp[-gamma b^(-sigma)t0/epsilon^2].     (GSF11)

This estimate is valid for the common fixed initial velocity marginal,
regardless of any initial correlation between X0 and V0. The kernel is
position independent; no spatial torus is introduced into X'=V.

The exact even row also gives a uniform square-martingale bound:

    E [V-V0]_T
      =E integral_0^T integral w^2 K_(N,epsilon)(V_t,V_t+w)dw dt
                         <=2Lambda T/(2-sigma).               (GSF12)

Thus Doob's inequality bounds E sup_(t<=T)|V_t-V0|^2 uniformly in N and
epsilon. All jumps are bounded and the symmetric-truncation drift is zero.
If the common initial support satisfies |X0|,|V0|<=M, choose ONE R so that

    P(sup_(t<=T)|V_t|>R)<=1/16                          (GSF13)

for every law. On the complementary actual event, |X_t|<=M+TR for every
t<=T. This is a probability estimate on the unchanged full bounded-jump
law, not a killed replacement.

## GSF4. The diagonal retains concentration after the tiny Gaussian copy

At each fixed N, the circle buffer d_N is positive. By GSF1,

    sqrt(h(epsilon))/(b epsilon) ->0.

Choose epsilon_N sufficiently small, decreasing to zero, so that:

- the reset error in GSF11 is <=1/16;
- for every a in [a_-,a_+], the Gaussian velocity component G_v with
  variance 2a h_N satisfies P(|G_v|>=ell_N d_N)<=1/16;
- the Gaussian spatial component with variance 2a h_N^3/3 satisfies
  P(|G_x|>1)<=1/16;
- ell_N d_N<1 and h_N is small enough for the desired buffered interval.

The same choices work for all amplitudes because their variances are
bounded by the a_+ variance. The two Gaussian coordinates may be correlated;
only their marginal tail bounds and a union bound are used.

By GSF9--11, at every t in [t0,T], the actual velocity modulo 2pi ell_N
lies in ell_N C_N with probability at least
1-40/(m^2 N)-1/16. If additionally |G_v|<ell_N d_N, the OBSERVED velocity
modulo that period belongs to ell_N E_N. Define

    A_N={v in [-R-1,R+1]:
                     v modulo 2pi ell_N lies in ell_N E_N},
    F_N=[-M-TR-1,M+TR+1] times A_N.                     (GSF14)

On the actual bounded-velocity event and the two Gaussian tail events,
the observed full phase belongs to F_N. Combining the four errors gives

    P((X_t,V_t)+(G_x,G_v) in F_N)
                  >=1-40/(m^2 N)-4/16>=1/2             (GSF15)

for all sufficiently large N, uniformly in t and a as stated.

There are at most C_R/ell_N+2 periods intersecting [-R-1,R+1]. The length
of ell_N E_N in one period is 2pi ell_N H(E_N). Hence

    |A_N|<=C_R H(E_N),       |F_N|<=C_(R,M,T)/(m^2 N)->0, (GSF16)

after increasing the fixed constant and using ell_N<=1. These are sets
in a FIXED compact phase box, not sets of small relative volume in an
expanding box. Equations GSF15--16 prove GSF3.

## GSF5. Density divergence and the meaning of the sharpness result

Gaussian convolution gives a smooth observed density at every h_N>0.
For p>1, Holder's inequality on the SAME F_N gives

    integral_(F_N) (rho_N^a)^p
           >=[integral_(F_N)rho_N^a]^p |F_N|^(1-p)
           >=2^(-p)|F_N|^(1-p) ->infinity.             (GSF17)

This bound is uniform on the buffered physical times and amplitude
interval. Integrating there proves the divergence of the coarse phase
occupation Lp functional. The same concentration disproves any fixed
superlinear Orlicz-density bound by uniform integrability.

Each actual law is also absolutely continuous before observation from
the common smooth f0: below its finite smallest shell it evolves by
additive kinetic noise/free transport, and above that shell only finitely
many proposals occur. Accepted/rejected proposals multiply and translate
phase densities, preserving absolute continuity. This fact is not needed
for GSF17, but confirms that no pre-existing singular initial probability
was used.

The conclusion is an order-sharp limitation of CGL's arbitrary-row phase
estimate. It does NOT imply a spatial-only concentration statement. The
small volume in F_N is entirely in the velocity coordinate. In fact for
these position-independent rows and a fixed smooth f0, the spatial marginal
has the uniform elementary bound

    ||Law(X_t)||_L-infinity <= integral_R sup_x f0(x,v)dv.         (GSF18)

To see this, condition on V0=v and its subsequent velocity path. X_t is
X0 plus a path-dependent translation. Integrating the conditional initial
spatial density gives the displayed bound; the factor Law(V0)(dv)
cancels its conditional normalization. This separates phase concentration
from the spatial communication problem particularly clearly.

Neither a backward solution nor an immutable spatially segregated sharp
profile is constructed. The exact target remains open.

## GSF6. Provenance and independent scope audit

Read completely and reconstructed:

- IM, ../../invariant_measure_probe.md, blob
  f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676, including Fourier identities,
  common reset, invariant smoothness, two-scale limit, IM2 concentration
  and IM3's actual real-velocity lift.
- CSI, alternative_common_start_phase_density_obstruction.md, blob
  bea4f5ad4d49885a09fdae9fb51b3c94de65084d. Root found NO_GAP in its
  common-start extension: uniform reset mixing, a fixed period scale to
  fit any positive buffer, actual maximal tails and full-dimensional
  projection all reconstruct. Its original full-row result has its own
  exact scope. GSF is a separate bounded-jump, shrinking-copy consequence.
- CGL, alternative_coarse_gaussian_density_lindeberg.md, blob
  30ccb3719267ffb6905b01a80228fee0fa2039a1, independently audited by root
  in root_audit_coarse_gaussian_and_threshold_correction.md,
  0a824cb8feb217b6d39348caa47fd05a347fcc7a.

The new parts are the finite-cell-cutoff adaptation, epsilon^(-2) mixing
scale, prescribed o(epsilon^2) observation diagonal, and the exact compact
coarse-density obstruction. No prior receipt is relabeled as an audit of
these new steps. Only scalar position and velocity are claimed here.
