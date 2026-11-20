# A risk-relative matrix heat potential and its exact operational limitation

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: auxiliary common-heat identity plus a source-zero calibration.
The proposed concave composition was suggested by `/root`. This note
reconstructs it and checks the surviving common-score issue. Neither the
calibration nor an auxiliary-prior example is a target counterexample.

## P1. Prior attempts checked before this refinement

The following complete old sources were fetched at the frozen main head
`67f603ab7a78ef6122432a831a8f25b6057f6be6` and read:

- `research/2026-10-30-second-window/age_power_coefficient_heat_potentials.md`,
  blob `6c2655ba1fcf8a13ef59bfcd09a990a66c2e76c0` (PCH). It constructs
  convex coefficient perspectives and a bounded-range inverse barrier,
  and explicitly retains the common-score coefficient mismatch PCH13.
  Its PCH12a also explains why dividing an O(p-1) coefficient curvature
  can cancel the apparent small endpoint factor.
- `research/2026-10-30-second-window/flux_small_mark_matrix_entropy_reduction.md`,
  blob `7ff14ed2226a827b81cd874b761d5b66d2e3f97a` (SMR). It extracts a
  finite posterior matrix from the ACTUAL small-mark row; it does not
  replace the full kinetic transport or tail operator.
- `research/2026-11-19-duality-regularisation/notes/challenge_original_mass_background_entropy_rectangle.md`,
  blob `8a5b81f5933f96e5f5bd4b48c1a191ab48f2ff2a`. Its passive matrix
  potential pays gradients under common heat, while its unweighted
  reverse-score physical error remains unpaid.

The exact binary-overlap composition below differs from those relative-
power/background functionals. It still must not be confused with an
operational equation for the original rough matrix label.

## P2. A finite common-heat theorem on the overlap carrier

At one fixed physical/current fraction, let n_i>0 and m_i be coefficient
numerators, i=0,1. Symmetric matrices use the Frobenius norm. Assume

    A_i=m_i/n_i,    |A_i|<=A_*,
    0<epsilon A_*^2<1,    q_*=1-epsilon A_*^2>0.

Apply the SAME auxiliary heat generator Delta_B, with B a fixed positive
matrix, to every component of n_i and m_i. Define

    r_i=n_i-epsilon |m_i|^2/n_i
        =n_i(1-epsilon |A_i|^2),
    Phi_k(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k), k>0,
    Psi(n0,n1,m0,m1)=Phi_k(r0,r1).                    (P1)

The map r_i is concave, because |m|^2/n is a convex perspective.
The overlap Phi_k is concave and increasing in each coordinate.
Consequently Psi is jointly concave on the retained convex coefficient
cone. Both maps are degree one, and

    q_* Phi_k(n0,n1)<=Psi<=Phi_k(n0,n1).              (P2)

The actual heat equation for r_i is

    (partial_theta-Delta_B)r_i
                    =2epsilon n_i |grad A_i|_B^2.    (P3)

This follows by directly expanding the quotient; no original derivative
of A is being postulated. Put r=r0+r1, beta_r=r1/r and

    c_k(beta)=(k+1)[beta(1-beta)]^(k-1)
                    /[beta^k+(1-beta)^k]^(2+1/k).

The exact common-heat chain gives, after integration in output,

    d/dtheta int Psi
      =2epsilon sum_i int T_i(r0,r1)n_i|grad A_i|_B^2
        +int r c_k(beta_r)|grad beta_r|_B^2,          (P4)
    T_i=partial_i Phi_k.

First prove P4 with compact cutoffs and positive smooth finite priors;
Gaussian observation and monotone cutoff passage give its usual
finite-measure version wherever the two finite endpoints exist.
No derivative in physical or operational time occurs in P4.

Since T_i=(Phi_k/a_i)^(k+1), P2 and r_i<=n_i imply

    T_i(r0,r1)>=q_*^(k+1) T_i(n0,n1).

Thus, for any finite auxiliary heat interval [0,H],

    2epsilon q_*^(k+1)
      int_0^H sum_i int T_i(n)n_i|grad A_i|_B^2 dtheta
        <=int Psi(H)-int Psi(0)
        <=E(H)-q_*E(0),                              (P5)
    E(theta)=int Phi_k(n0(theta),n1(theta)).

This is an actual native-overlap carrier for coefficient-gradient
payment. It is stronger than an unweighted population-mass estimate.
The exact endpoint is still `E(H)-q_*E(0)`; replacing it by a small
multiple of E(H) is not justified when the heat gain E(H)-E(0) is large.
Nor does P5 supply the operational variation of m_i.

## P3. Why the common-score term is a different obligation

In the power-height local action the complete original matrix identity
contains both coefficient gradients and a term involving

    (A_1-A_0) grad log(n0+n1).

P4 pays grad A_i. It does not pay the displayed common-score factor.
There is an elementary reason why no bound of that factor by the
height-curvature source ALONE can hold on arbitrary latent priors.

Take one common carrier consisting of a bit J with probabilities 1/2.
On J=0 and J=1 let the actual frozen Gaussian bridge variances be
respectively a_0 Q s and a_1 Q s, with 0<a_0!=a_1<infinity. These are
legitimate constant-row Gaussian SDR fibres. Give the two colours
constant endpoint heights on each fibre:

    (U_0,U_1)=(1,L) on J=0,
    (U_0,U_1)=(L,1) on J=1,      L>1.                (P6)

The arithmetic-height martingales are constant. EVERY height birth,
current and entrance Bregman is zero. There is no initial-germ issue.
Write e=L^(-p) in (0,1). Observe the bridge with a common Gaussian whose
heat matrix is C_s=C_0-bQ s in the current direction, choosing C_0 so
that it stays positive. If p_j(s,.) denotes the resulting Gaussian
probability density on fibre J=j, then

    n0=(p_0+e p_1)/2,   n1=(e p_0+p_1)/2.             (P7)

At s=0 the two p_j agree, so beta=1/2 everywhere and
`E(0)=(1+e) phi_k(1/2)`. For every s>0 at which a_0!=a_1, their
covariances differ, hence beta is nonconstant. Strict concavity of
phi_k and its mass-preserving Jensen inequality give

    E(s)<E(0).                                      (P8)

The smooth E therefore has negative derivative somewhere despite zero
height source. The complete local inequality must retain a genuine
coefficient/common-score allowance or another additional mechanism.
This is precisely the role currently played by the risk-log history.

The same observation applies to any proposed OPERATIONAL monotonicity
of Psi in P1. Here all linear variables (n_i,m_i) have conserved total
masses, and are mixtures of two distinct fixed vectors with densities
p_j. Initially their vector ratios are constant in output. Concavity
therefore makes the initial integrated Psi maximal for those masses.
It becomes strictly smaller as the two row distributions separate
(the coefficient perspective is strict when their A labels differ).
The unknown operational coefficient evolution cannot be discarded.
Auxiliary heat increases Psi; the original heteroscedastic evolution
need not do so.

This calibration is deliberately NARROW. Its heights are fixed per
latent row. The native problem ties both heights to one continuous
spatial field and its full original receiver/source law over a physical
interval. P6--8 do not construct such a native failure family, refute
its source correlations, or refute the target theorem. They only show
that source positivity, shared carrier, and bounded matrices alone do
not close the common-score gate.

## P4. Surviving next action

P5 can replace a crude Gaussian upper bound for the coefficient-GRADIENT
part if its auxiliary endpoints and operational/age variation can be
placed on the exact rectangle. The remaining common-score contrast must
use the native spatial/source correlation, a signed row cancellation,
or a genuinely relative observed-error estimate. It cannot be erased
by calling the original matrix a passive label in operational time.
