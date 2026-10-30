# All-coupling logarithmic cost controls posterior risk over noise scales

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete analytic lemma; author reconstructed; independent audit
requested. This is an implication for finite measures. It does not by
itself establish the required all-coupling logarithmic bound for a
kinetic receiver prior.

## LPD1. Statement and exact posterior normalization

Let mu_0,mu_1 be finite nonnegative Borel measures on R^m and put
M=mu_0(R^m)+mu_1(R^m). A partial coupling is a nonnegative measure pi
on R^m x R^m whose two marginals are bounded by mu_0,mu_1. Set

    K=sup_pi int log^+(1/|x-y|) pi(dx,dy).             (LPD1.1)

The logarithm is infinite on the diagonal. Let q be any probability
density on R^m with a finite beta moment

    A_beta=int |z|^beta q(z)dz<infinity,
    beta>0.

No symmetry, Gaussian bound, or semigroup property is required. For
0<e<=1 let q_e(z)=e^(-m)q(z/e), p_i,e=q_e*mu_i, and define the
unnormalized binary posterior variance

    R_q(e)=int p_0,e(z)p_1,e(z)/(p_0,e(z)+p_1,e(z))dz, (LPD1.2)

with zero integrand when the denominator vanishes. If M>0, this is
M times the posterior variance for the probability prior obtained
by normalizing mu_0+mu_1. In particular R_q(e)<=M/4.

Then

    int_0^1 R_q(e) de/e
          <=4K+C_(m,beta)(1+A_beta)M.                (LPD1.3)

Only the ALL-partial-couplings bound in (LPD1.1) is used. An estimate
for the product coupling mu_0 tensor mu_1 is not a substitute.

## LPD2. One finite coupling matches every nested grid level

Fix u in [0,1)^m. For integers j>=0 use the translated nested dyadic
grid

    G_j(u)={u+2^(-j)(k+[0,1)^m): k in Z^m},
    a_j(u)=sum_(Q in G_j(u)) min(mu_0(Q),mu_1(Q)).

For each finite N there is a partial coupling pi_(N,u) such that

    pi_(N,u)(Q x Q)=min(mu_0(Q),mu_1(Q))
    for every Q in G_j(u), 0<=j<=N.                  (LPD2.1)

Here is a finite-level construction, including unequal total masses.
In every level-N cube, couple the smaller of the two restricted
masses, using a scaled product coupling if both are positive. The
uncoupled remainder in that cube has only one color. At level N-1,
couple opposite-color remainders from its children until one color
is exhausted. Continue up to level zero, separately in every
level-zero root cube. The countably many roots have total mass at
most M, so their sum is a finite measure. Within a child already
processed, no later coupling can place both endpoints there: only
one color remained. This proves (LPD2.1) at all levels and preserves
both marginal bounds. No infinite-depth limiting coupling is needed.

If x,y lie in the same level-j cube, then |x-y|<=sqrt(m)2^(-j).
Consequently, with C_m=1+log_2^+(sqrt(m)),

    sum_(j=0)^N 1_{x,y in same G_j(u) cube}
       <= C_m+log^+(1/|x-y|)/log(2).                 (LPD2.2)

Apply this to pi_(N,u). Its mass is at most min(mu_0 mass,mu_1
mass)<=M/2. Equations (LPD2.1)--(LPD2.2) imply

    sum_(j=0)^N a_j(u)<=C_m M/2+K/log(2).

Monotone convergence in N gives the uniform bound

    sum_(j>=0) a_j(u)<=C_m M/2+K/log(2).             (LPD2.3)

Cube-boundary atoms cause no problem: half-open cubes partition
space, and the diameter estimate remains valid.

## LPD3. The posterior itself supplies a partial coupling

For every e>0 define

    pi_e(dx,dy)=mu_0(dx)mu_1(dy)
       int q_e(z-x)q_e(z-y)/(p_0,e(z)+p_1,e(z)) dz.   (LPD3.1)

Again a zero denominator contributes zero. Tonelli gives

    pi_e(R^m x R^m)=R_q(e).

Its first marginal has density, relative to mu_0,

    int q_e(z-x) p_1,e(z)/(p_0,e(z)+p_1,e(z)) dz<=1.

The second marginal obeys the same bound. Thus pi_e is a literal
partial coupling; no posterior denominator has been discarded or
replaced by an unrelated marginal density.

For every r>0, if |x-y|>r then either |z-x|>r/2 or |z-y|>r/2. Apply
the same marginal bound before integrating the corresponding tail.
Writing U for a q-distributed variable yields

    pi_e{|x-y|>r}<=M P{|U|>r/(2e)}
                       <=M A_beta(2e/r)^beta.       (LPD3.2)

This estimate is valid for arbitrary priors, including singular
priors, atoms, unequal masses, and noncompact supports.

## LPD4. Random grid and an integrable tail

Give u the uniform probability law on [0,1)^m. At a grid side length
l=2^(-j), direct averaging of the coordinate shifts gives

    P_u{x,y in same G_j(u) cube}
         =product_(a=1)^m (1-|x_a-y_a|/l)_+.

If |x-y|<=r and l>=2 sqrt(m)r, the probability is at least 1/2,
because the sum of the coordinate ratios is at most 1/2. For every
partial coupling pi, its mass in Q x Q is bounded by both mu_i(Q).
Apply this fact to pi_e and average the grid:

    E_u a_j(u)>= (1/2)pi_e{|x-y|<=r}
       >=(1/2)[R_q(e)-M A_beta(2e/r)^beta]           (LPD4.1)

whenever l>=2 sqrt(m)r.

Set A=2 sqrt(m), e_0=A^(-2), r=sqrt(e). For 0<e<=e_0 select j(e)
by

    A sqrt(e)<=2^(-j(e))<2A sqrt(e).

This gives j(e)>=0. From (LPD4.1),

    R_q(e)<=2 E_u a_(j(e))(u)
                           +2^beta M A_beta e^(beta/2). (LPD4.2)

The inverse image of any j is an interval with logarithmic length
2 log(2). Therefore (LPD2.3) implies

    int_0^(e_0) 2 E_u a_(j(e))(u) de/e
       =4 log(2) E_u sum_(j>=0) a_j(u)
       <=4K+2C_m log(2) M.                          (LPD4.3)

The tail in (LPD4.2) has integral

    (2^(beta+1)/beta) M A_beta e_0^(beta/2).

Finally int_(e_0)^1 R_q(e)de/e<=(M/4)log(1/e_0). These three
estimates prove (LPD1.3). In particular, there is no fixed positive
tail error integrated over infinitely many logarithmic scales.

The choice r=sqrt(e) is deliberate. Enlarging by a fixed factor
r=Le would leave a constant additive tail in (LPD3.2), whose
logarithmic integral need not be finite. Any power e^a with
0<a<1 would also work, at a changed finite constant.

## LPD5. Joint spacetime input and exact-time observations

Apply the lemma in m=d+1 to two finite priors nu_i on (t,x). Let
U=(N,S), where N is a standard scalar Gaussian and S is the spatial
marginal of a unit-age scalar kinetic stable copy, independently of
N. This product law has a density and a finite beta moment for any
0<beta<sigma; one may fix beta=sigma/2. Its constants depend only
on d,sigma and the fixed scalar copy intensity.

For the binary color I, consider the noisy observation

    O_e=(T+eN,X+eS).

The exact-time observation O'_e=(T,X+eS) is more informative:
O_e is obtained from O'_e by adding independent noise to its time
coordinate. Conditional variance, or the minimizing property of the
posterior squared-error estimator, therefore gives

    R(I | O'_e)<=R(I | O_e).                         (LPD5.1)

This statement also holds for unnormalized finite priors, by first
normalizing their total mass. No independence of T and X is needed.

The spatial marginal G_h^x of the scalar kinetic stable copy has
the exact scaling G_h^x=law h^((1+sigma)/sigma)S. If the full
observation contains (T,X+G_h^x,V+G_h^v), discarding its velocity
coordinate gives O'_e at e=h^((1+sigma)/sigma). Additional observed
variables can only decrease risk. Consequently

    int_0^1 R(I | T,Z+G_h,additional observations) dh/h
       <=[sigma/(1+sigma)]
          [4K+C_(d,sigma)(1+A_(sigma/2))M],         (LPD5.2)

provided K is the all-partial-couplings logarithmic cost for the
JOINT (T,X) color priors. The joint copy need not have independent
position and velocity components; only its spatial marginal was
used. Gaussian spatial noise is the special case of LPD1 with q
Gaussian and requires no stable-copy input.

## LPD6. Truncated costs and the remaining kinetic premise

The finite-depth proof also permits a truncated cost. Indeed the
left side of (LPD2.2) is at most N+1, hence it is bounded by

    C_m+[min(log^+(1/|x-y|),(N+1)log(2))]/log(2).

Thus a uniform bound on all partial couplings for that truncated
logarithm bounds the grid sum through level N and the corresponding
noise-scale integral above e_0 2^(-2(N+1)). This formulation avoids
using a finite-alpha sharp modulus below the scales where its
linearized logarithmic bound is valid.

To apply the full Dini conclusion to a limiting actual receiver law,
one must separately establish (LPD1.1) for its joint spacetime color
priors, with the SAME receiver weighting and observation. A bound
for one independent cross-pairing, or a bound for every fixed
positive truncation without a uniform constant, is insufficient.
Likewise this lemma supplies a finite logarithmic-scale integral;
it does not assert a power rate R_q(e)<=C e^gamma or a vanishing
scale integral uniformly over an unproved family of receiver laws.

This note is self-contained apart from the standard exact scalar
kinetic-copy scaling used only in LPD5. Its proposed use is to pay
the R(h)/h scale-motion debit in SPA; all actual-law, sharp-field,
and receiver-weight interfaces remain separate obligations.

## LPD7. Reconciliation with the inherited Dini result

After this independent reconstruction, the following inherited sources
were fetched and read in full:

- LDB, `../2026-10-28-continuation/rank_log_transport_dini_label_blur.md`,
  blob `77bbb229a15e1a8fba87e97ccff2d449c7209c28`.
- LDN, `../2026-10-28-continuation/rank_log_transport_dini_noise_extension.md`,
  blob `4edb8c5cea96a4e51bebc82d3a9669dc273392f8`.
- BDC, `../2026-10-28-continuation/row_binary_dini_commutator.md`,
  blob `194f213fa829d6d1ce9edbb10fbb0aae07b642ec`.
- BSD, `../2026-10-28-continuation/row_binary_shannon_dini_interface.md`,
  blob `ca96985393c1a2d8a17ab3f3d6b46e28175bf24c`.

LDB already proves the same underlying all-subcouplings-to-Dini
implication using the SAME finite nested matching and a random-grid
classifier. LDN permits merely a finite logarithmic noise moment, which
is stronger than LPD1's positive-moment assumption. BDC/BSD already
use that result to pay actual original-row binary posterior currents,
including a vanishing microscopic tail for one fixed stopped law.

Accordingly LPD is an alternate exact posterior-coupling proof and an
explicit joint-spacetime/data-processing interface, not a first Dini
mechanism or a communication theorem. The inherited priority and the
remaining original-law communication obligation are unchanged.
