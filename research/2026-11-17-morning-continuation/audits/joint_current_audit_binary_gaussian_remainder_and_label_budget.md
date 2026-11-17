# Independent audit of binary Gaussian remainders and radial label work

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Audit identifier: **ABGR27**, version 1.
Target: BGR27 version 2,
`../notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
frozen blob `bd492bf2be595774ac9e6634a668012f8a67462c`.

**Finding: NO_GAP_FOUND within the stated auxiliary scope.**

I read the complete original v1, blob
`6a781c7675408f70c4f76e6bd3f6c326e0e73571`, and every v1/v2 change.
Version 1's unconditional-looking PFF invocation required a source
scope qualification. Version 2 keeps PFF's exact same natural-cohort
hypothesis and supplies a separate direct full-phase layer-cake proof
on GGF's own original stopped law. The latter level sets are explicitly
restricted to the actual CPB box. These revisions resolve that issue.
The original Gaussian estimates and signed identities are unchanged.

## 1. Original-noise weighted posterior logarithms

For 0<=D<=1, E D=b, split the Gaussian noise at a structural multiple
of sqrt(log(e/b)), with an additional fixed offset depending on a_0.
On the bounded region use mass b. On its complement the Gaussian
tail, with D<=1, pays the polynomial times exp(a|xi|) by O(b^2).
This proves BGR2 uniformly in 0<=a<=a_0, including a finite population
of mass smaller than one. No independence of D and the noise is used.

For BGR3 put L=log(1/u_I). On L<=8 ell(B), the ratio
L/(1-exp(-L)) is at most C ell(B). Thus BGR2 applies to
D=1-u_I, whose mass is 2B. For the complementary tail, conditional
on Y,

    E[L^2 1_(L>8 ell(B))|Y]
      =sum_i u_i log^2(1/u_i)1_(u_i<exp(-8 ell(B)))
      <=C ell(B)^2 exp(-8 ell(B)).

Its finite-population integral obeys the same bound. Cauchy--Schwarz
with the uniformly finite Gaussian second moment of W_(k,a) makes
this tail smaller than the displayed BGR3 bound. This verifies the
extra logarithm without declaring a posterior log to be bounded.

## 2. Full same-prior Taylor remainder and its binary pairings

Whitening turns every physical increment Lw into h=C^-1/2 Lw.
Under BGR4, |h|<=C b/sqrt(theta) for the stated small marks.
The fourth Gaussian derivative at xi-th equals the ORIGINAL
Gaussian density at xi times a fourth-degree polynomial and the
likelihood ratio exp(t xi.h-t^2|h|^2/2). For bounded |h| this is
dominated by C(1+|xi|^4)exp(a|xi|), with exactly the stated a.
Integration of |h|^4 against the complete original even mark row
gives

    C Lambda theta^-2 R^-4 (bR)^(4-sigma)
      =C Lambda b^(4-sigma)theta^-2 R^-sigma.

This proves BGR7 with each original tag and latent row history
still attached to its own Gaussian likelihood. No widened-prior
posterior is substituted.

The derivative of B=int P_0 P_1/(P_0+P_1) with respect to P_0
is u^2 and with respect to P_1 is (1-u)^2. Therefore BGR8 and
BGR9 follow with D=(I-u)^2, whose mass is exactly B. For the
power polarization its gradient is p P^(p-1)(1-u_i^(p-1)).
The elementary bound 1-u_i^(p-1)<=(p-1)log(1/u_i), followed by
BGR3, gives BGR10 with its genuine p-1 factor. It is not a
subtraction of separate density-power upper bounds.

With theta comparable to b^(2-sigma), the factor theta^-2 changes
b^(4-sigma) to b^sigma, exactly as BGR11 records. The finite-width
integral estimate BGR12 follows by the stated split at B=M^-2;
the small-B branch is handled by monotonicity below a fixed
structural threshold and an adjusted constant on the remaining
compact range. Every copy-amplitude and density-inflation premise
in BGR13 remains explicit.

## 3. The three weighted Gaussian score bounds

The posterior derivative identities BGR14 are correct for the
original Gaussian channel: its score is -C^-1/2 xi, and quotient
differentiation subtracts the appropriate conditional mean.
Finite latent mass suffices because Gaussian derivatives are
bounded at each fixed positive covariance.

For bounded labels, the conditional covariance bound for grad A_i
gives 4M^2 E[|xi|^2|Y,I=i]. Multiplying by P U and summing colors
uses the exact identity

    int P U sum_i E[|xi|^2|Y,I=i]
                      =E[(1-u_I)|xi|^2].

BGR2 with mass 2B proves the first BGR15 estimate. For the density
score, conditional Jensen and |Delta|<=2M reduce the integral to
E[U(Y)|xi|^2], with bounded weight U of mass B. For the binary
Fisher term, grad u in whitened coordinates equals
-U(m_1-m_0), m_i=E[xi|Y,I=i]. Hence its square divided by U is
U|m_1-m_0|^2, paid by the same preceding identity. This proves
all three estimates, including

    int P |C^1/2 grad u|^2/U <=C B log(e/B).

No posterior covariance floor or actual phase density is used.

## 4. Signed scalar currents and moving labels

I independently reconstructed the two integrations by parts for
h(u)=u(1-u). The physical Brier derivative is

    2 int P U(Delta'+Delta g)u'
      +2 int P[u A_0+(1-u)A_1](u')^2.

Subtracting it from the common copy derivative gives precisely
BGR16. Maximizing -2U L x-2lambda x^2 in x gives the BGR17
constant U^2 L^2/(2lambda). The Shannon calculation gives
U L^2/(4lambda). Thus the score term and signs have not been
dropped. The exact density-power integration by parts yields
BGR18 before any color subtraction, and its p down to one limit
agrees with the stated Shannon formula. BGR19 is the inherited
correct polarized unit-heat identity; it is not sign definite.

For the radial label, polar coordinates give the exact a.e.
logarithmic derivative BGR21. Bounded measurability is sufficient
for radial absolute continuity; Fubini gives the corresponding
joint a.e. statement for an arbitrary finite latent population.
At a fixed prior and covariance, differentiation of
Phi_1=int P U|Delta|^2 gives the factor 8 M_b M'_b B.
Differentiating the BPF5 identity gives exactly the two terms in
BGR23. The notation LABEL correctly excludes the covariance,
prior, and focal-map derivatives. The static GSP moving-label
countertest is therefore not contradicted by this calculation.

## 5. Correct source and phase-domain bookkeeping

PFF5--6 are hypotheses about one specified original decoder on
its own natural cohort. They are not consequences of the raw
phase near-bit estimate on GGF's original q_s law. In particular
GSM10 only advertises its raw-position alpha^kappa error.
Version 2 now keeps this distinction explicit.

For GGF's stopped original law the needed replacement is valid:
use the SAME clipped W_j and restrict both phase level sets to
the original CPB box, which contains every alive state. Its sharp
kinetic modulus separates levels b_0 alpha z and 1-b_0 alpha z
by exp(-gamma z), for z>=z_0 and alpha z<=c_f. At noise scale
R=exp(-z), the GSP reconstructed kinetic Gaussian crosses that
gap with a superexponentially small probability in z. A wrong
original tag is otherwise contained in the actual event
1_alive |clip(W_j)-I|>b_0 alpha z.

Layer cake on that event gives its integral at most the SAME
alive error divided by b_0 alpha. Remove the fixed-alpha
classical error after declaring the finite positive-floor family.
This proves BGR26 and hence the actual original-law label budget.
Birth S and physical-time weights remain inside that calculation.
The alive measure is never normalized by its surviving mass.
No sharp modulus of the cutoff field outside the box is used.

## 6. Scope retained after the audit

The new verified ingredients are the original-Gaussian binary
fourth-remainder estimate, the risk-weighted score bounds, and
the paid pure radial-label variation. They repair specific
losses in earlier absolute or mismatched-prior estimates.
They do not provide a sign for the full matrix heat derivative,
pay the complete joint killed collision/exit current, or
identify all four faces of a closing native rectangle.

The full target remains open. The next action is the complete
same-law signed current with those terms combined before any
separate absolute estimates.
