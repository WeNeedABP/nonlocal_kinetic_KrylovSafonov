# Finite frequency grids preserve the Fourier reserve; bounded contrast does not

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **FGA**, version 1.
Status: auxiliary approximation and proper-class obstruction proofs;
independent audit requested. Neither is a target counterexample.

The first result makes the passage from finite frequency libraries to FMP
rows concrete at the level of actual full-activity path laws. The second
shows that the Fourier total-variation reserve is a real extra hypothesis,
even for smooth, scalar-in-mark, fixed-contrast multipliers. In particular,
finite Fourier approximation alone cannot remove that hypothesis.

## 1. Exact hypotheses and finite-grid construction

Use FMP v1's normalization and notation: sigma in (0,2), transport X'=V,
complete isotropic stable measure nu_sigma, a0>epsilon>=0, and explicit
Borel data Gamma_(r,w), b, even in the physical mark w, with Gamma a
subprobability measure and |b|<=1. Put theta=(xi,zeta), z=(x,v), and

    q(r,z,w)=a0+epsilon Re int b(r,w,theta)
                              exp(i theta.z) Gamma_(r,w)(dtheta).  (FGA1)

Choose R_n increasing to infinity and mesh radii h_n decreasing to zero.
Partition the closed ball |theta|<=R_n into finitely many Borel cells
C_(n,j), each of diameter at most h_n, and choose a fixed representative
theta_(n,j) in each nonempty cell. The cells and representatives do not
depend on r or w. Define

    a_(n,j)(r,w)=int_(C_(n,j)) b(r,w,theta) Gamma_(r,w)(dtheta),
    q_n(r,z,w)=a0+epsilon Re sum_j a_(n,j)(r,w)
                                             exp(i theta_(n,j).z). (FGA2)

Every coefficient is Borel and even in w, and

    sum_j |a_(n,j)(r,w)| <= Gamma_(r,w)(|theta|<=R_n) <=1.           (FGA3)

Thus the same reserve a0>epsilon holds for every q_n. All physical
marks, including the complete large tail and arbitrarily small marks,
remain. There is no deletion of the physical perturbation activity.

Each q_n is globally Lipschitz in z with a bound at most epsilon R_n.
No uniform bound for these Lipschitz constants is claimed or needed.
To place q_n literally in FMP1, use the atomic subprobability kernel
sum_j |a_(n,j)| delta_(theta_(n,j)) and the phase a_(n,j)/|a_(n,j)| on
nonzero atoms; assign zero phase at zero coefficients. If representatives
coincide, merge their coefficients first. This is a Borel kernel.

For any compact set K of phase states with |z|<=L,

    sup_(z in K)|q_n(r,z,w)-q(r,z,w)|
      <=epsilon [L h_n+Gamma_(r,w)(|theta|>R_n)] ->0               (FGA4)

for every fixed (r,w). The elementary inequality
`|exp(i alpha)-exp(i beta)|<=|alpha-beta|` proves the mesh part;
monotone exhaustion of a finite measure proves the discarded frequency
tail. No first frequency moment appears.

## 2. Convergence of the actual complete path laws

Let P_n and P be the unique FMP laws for q_n and q, from a fixed
deterministic starting time and probability law, on a finite time
interval. Then

    P_n converges weakly to P in the cadlag phase path space.       (FGA5)

The same conclusion holds for weakly convergent initial probability
laws. This is a result for a fixed approximated row and a specified
approximating sequence. It is not a rate or a uniform approximation
theorem over all Fourier kernels.

Here is the actual-law proof. For a smooth compactly supported phase
test phi, the second velocity difference has the bound

    |delta_w^2 phi(z)| <= C_phi min(|w|^2,1).

Combining FGA4 with this integrable physical-mark bound gives, for
each r and compact K,

    sup_(z in K)|(A_r^(q_n)-A_r^q)phi(z)| ->0.                    (FGA6)

The generator values are uniformly bounded in r,z,n. Their transport
part is the same, and `v.grad_x phi` is bounded on its compact support.
For each r, the limit A_r^q phi is continuous in the state by FMP's
Fourier dominated-convergence argument.

FMP6 applies to all q_n with the same constant a0+epsilon, so the
velocity paths are tight without any large-jump first moment. The
identity X_t=X_s+int_s^t V_r dr gives tightness of the position and
its integral identity. For a tight family of starting laws, first
restrict the starts to a compact set of arbitrarily large mass.

Take any weakly convergent subsequence and its Skorokhod realization.
At almost every physical time r the realized states converge. On
each finite path interval their ranges lie in a common sample-dependent
compact set once the subsequence is sufficiently far along. FGA6 and
the fixed-r continuity of the limit generator therefore imply

    A_r^(q_n)phi(Z_r^n) -> A_r^q phi(Z_r)

at almost every r. Uniform boundedness passes the time integral by
dominated convergence. The same no-fixed-time-jump estimate used in
FMP permits passing compact-test martingale identities at deterministic
times, first for bounded continuous cylinder factors and then by the
usual monotone-class extension. The limit is the q martingale law.
FMP uniqueness identifies every subsequential limit as P and proves
FGA5. This proof uses only state continuity at the current physical r;
the Fourier kernel and coefficients may be merely Borel in time.

Position is continuous under every law, and the uniform velocity
increment estimate rules out deterministic-time velocity jumps. Hence
for every fixed t and spatial frequency k,

    Phi_n(t;k) -> Phi(t;k).                                         (FGA7)

Any annular estimate of the RFC2 form, uniform in finite-library size
and frequencies, passes to the actual limiting law by Fatou in (t,k).
The same is true for the squared annular estimate. Consequently the
finite-grid reduction can be used as an alternative interface for the
spatial density bounds when those uniform finite-library bounds have
been proved. It does not enlarge the admissible contrast threshold.

## 3. A full-activity row with no uniform physical-state Lipschitz norm

For any fixed m>0 and d>=1, an explicit FMP row is

    q(r,x,v,w)=a0+epsilon cos(|w|^(-m) x_1), w!=0.                (FGA8)

Take Gamma_(r,w) to be the point mass at
`(xi,zeta)=(|w|^(-m)e_1,0)` and b=1. It is Borel and even in w,
with total mass one. The spatial Lipschitz constant of the fixed-mark
row is epsilon |w|^(-m), which has no uniform bound as w tends to
zero. The perturbation is present down to arbitrarily small marks.

FMP therefore supplies its unique actual full-activity law at every
epsilon<a0. RFC26, at its stated small-contrast threshold, supplies
the same spatial column estimates without assuming a uniform
state-Lipschitz or frequency-moment bound. This example distinguishes
the newer law interface from an individual uniform Lipschitz premise;
it is not evidence for arbitrary measurable state dependence.

## 4. Uniform pointwise contrast permits arbitrarily large Fourier variation

The following elementary construction is in one scalar spatial
coordinate and hence embeds in every d>=1. Define polynomial pairs

    P_0(z)=Q_0(z)=1,
    P_(n+1)(z)=P_n(z)+z^(2^n) Q_n(z),
    Q_(n+1)(z)=P_n(z)-z^(2^n) Q_n(z).                           (FGA9)

Both polynomials have degree 2^n-1 and coefficients in {+1,-1}; the
two blocks of powers are disjoint at each recursion. On |z|=1,

    |P_(n+1)|^2+|Q_(n+1)|^2=2(|P_n|^2+|Q_n|^2)=2^(n+2).

Set N=2^n and

    p_n(x)=Re[exp(ix) P_n(exp(ix))]/sqrt(2N).                    (FGA10)

Then p_n is real, smooth, 2pi-periodic, has mean zero, and satisfies
|p_n|<=1. Its nonzero Fourier coefficients are at the frequencies
1,...,N and -1,...,-N, all with magnitude `1/(2 sqrt(2N))`. Thus

    sum_(k in Z)|hat p_n(k)| = sqrt(N/2).                       (FGA11)

Now keep a0>epsilon>0 FIXED and take the original row

    q_n(x,v,w)=a0+epsilon p_n(x_1).                              (FGA12)

Every row has the same pointwise ellipticity bounds a0-epsilon and
a0+epsilon, is increment-even, and is independent of velocity, time
and physical mark. Nevertheless its nonconstant Fourier variation is
epsilon sqrt(N/2), which diverges. This remains true even if one
tries to represent it using noninteger frequencies or a different
constant baseline, as proved next.

## 5. Why a different Fourier representation cannot evade the bound

Suppose a finite complex Borel measure mu on R represents a real
function as `Re int exp(i theta x) mu(dtheta)`. Replace mu by

    mu_sym=(mu+overline{mu(-dtheta)})/2.

Its total variation is at most that of mu, and its Fourier transform
is exactly the represented real function. For any integer k, averaging
against exp(-ikx) on [-R,R] gives

    (2R)^(-1)int_(-R)^R exp(-ikx) hat mu_sym(x) dx
      =int sinc(R(theta-k)) mu_sym(dtheta) ->mu_sym({k}).        (FGA13)

The last step is dominated convergence against a finite total variation
measure. For a trigonometric polynomial the left side tends to its
k-th Fourier coefficient. Hence every such representation has atoms
at its integer frequencies with exactly those coefficients; its total
variation is at least the sum of their absolute values.

If a representation is originally in the full (xi,zeta) phase
frequency space, restrict the physical state to x=x_1 e_1, v=0 and
push the measure forward by (xi,zeta)->xi_1. Total variation cannot
increase under this pushforward, so the same lower bound holds.

Consider any attempted FMP-type representation of FGA12 with a
possibly different positive baseline A:

    q_n=A+Re int exp(i theta.z) mu_(r,w)(dtheta),
    ||mu_(r,w)||_TV <=E<A.                                      (FGA14)

At every (r,w), FGA13 forces

    ||mu_(r,w)||_TV >= |a0-A|+epsilon sqrt(N/2).                 (FGA15)

If A>=a0, combining FGA14--15 requires
`epsilon sqrt(N/2)<a0`. If A<=a0, it requires the still stronger
`epsilon sqrt(N/2)<2A-a0<=a0`. Therefore

    epsilon sqrt(N/2)>=a0

precludes EVERY strict-reserve representation of the form FGA14,
including arbitrary complex measures and arbitrary choices of the
baseline. This is stronger than failure of the particular displayed
finite Fourier series to have small coefficients.

## 6. Exact consequence and limits of the obstruction

FGA1 is closed under the explicit approximation in sections 1--2 with
the same reserve. Pointwise ellipticity, however, does not imply a
uniform Fourier reserve, even for the smooth scalar rows FGA12.
Consequently replacing an arbitrary measurable row by finite Fourier
polynomials, and then invoking FMP/RFC with constants depending only
on pointwise contrast, requires a new argument. The needed variation
control cannot be supplied by a choice of Fourier representation.

This is only an obstruction to that representation-based extension.
It does not contradict the established general-row small-contrast
Holder theorem, does not show that the densities of FGA12 are rough,
and does not produce a classical-solution counterexample to the
authoritative target. These rows may admit other direct arguments.

## Version bindings

- FMP v1, `fourier_measure_full_activity_martingale_problem.md`,
  **f61c863c3375a4b1fafcf8c65dceda872340ddc6**; matching root audit
  `../audits/root_audit_fourier_measure_full_activity_martingale_problem.md`,
  **0b02deaf61f031ad5797c7af79dff6864a9435e5**.
- RFC26 v1, `fourier_reciprocal_frequency_columns_for_timewise_measure_rows.md`,
  **5d6b0db80435203876afb7475a595f3931a4049e**; its candidate density
  conclusions are used only at their explicit proper-class/small-contrast
  scope, with the corresponding version-bound reviews recorded separately.
- The broad arbitrary-Borel-row small-contrast target regime predates
  these notes; see
  `../../../research/legacy-root/notes/undated/small_contrast_holder.md`
  and the frozen SH proof/audits linked by current repository navigation.

The polynomial recursion and representation lower bound are proved here;
no numerical diagnostic is used as a proof premise.
