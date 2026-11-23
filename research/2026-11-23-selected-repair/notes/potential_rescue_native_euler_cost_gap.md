# Reconstructed rescue: native Euler cost-gap and entropy estimate

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **ECR37-R**.
Status: complete reconstructed proof of a previously frozen result. The
executor became unavailable at approximately 15:34 UTC before publication.
The original ECR37 source had Git blob
`4c352d5a6f41e187ed6a1bdeab9d1356dc70f24d`; its independent audit was
`7604091d451f17aaeea32d0a8a72e377a73e7d6e`. The original bytes were
compacted out of this agent's accessible context. THIS IS A NEW VERSION,
not a claim to reproduce those exact bytes or automatically inherit that
exact-version audit. The result and proof are reconstructed below.

## 1. Actual-law assumptions and exact measures

Work on a fixed closed positive elapsed-time band and a fixed positive
observer-age band. The actual original law has probability marginal mu_p.
Uniformly for centers in each fixed phase compact,

    mu_p(B(z,r))>=c r^Q,       0<r<=r_0.                 (R1)

This is the inherited PBO theorem
`../../2026-10-30-window/cutoff_polynomial_terminal_open_box_support.md`,
`5df855a7c457bcaa7dc56f69e56139f3951b4044`, with matching audit
`2f89684ef0f60cac547691faa456b064bbc3ffe0`. Its uniform bounded-target
extension and legitimate fixed-native-stage-before-p order are NPR37,
`potential_native_polynomial_base_and_hopf_lax_rates.md`,
`f4f9911ab892b00430116eb2e4d469c0ef4f462a`, audited at
`05ec776382e8ff35afef634583b3c8425895919e`. R1 is a ball-mass estimate,
not a density or common-submeasure theorem.

Fix one original native feature u in [0,1] BEFORE p, with fixed compact
support, bounded first phase derivatives, and sup u>=u_*>0. These
bounds may be uniform on the declared time band at this fixed classical
stage. They are not assumed uniform across classical stages. Fix a
constant a_0>0 and put

    b(z)=-a_0 log u(z), with b=+infinity if u=0,
    Gamma=p Sigma, lambda_* I<=Sigma<=Lambda_* I,
    Q_Sigma(e)=e^T Sigma^(-1)e/2,
    I(y)=inf_z [b(z)+Q_Sigma(y-z)],
    A(y)=K_(p Sigma)*(exp(-b/p)mu_p)(y), P=K_(p Sigma)*mu_p,
    R=A/P, B=K_(p Sigma)^*(R^(p-1)), C=exp(-b/p)B.     (R2)

The source exponent a_0=2alpha is the VSL case. A nonzero slot is
assumed; a zero slot is omitted. Define the literal finite Euler joint

    dPi(z,y)=mu_p(dz)K_(p Sigma)(y-z)exp(-b(z)/p)R(y)^(p-1)dy.

Its output marginal is P R^p dy and its source marginal is C mu_p.
Conditional on y, its source law is the genuine Gibbs law

    Q_y(dz)=exp[-(b(z)+Q_Sigma(y-z))/p]mu_p(dz)/Z_y,
    Z_y=int exp[-(b+Q_Sigma(y-.))/p]dmu_p.             (R3)

Let

    G(y,z)=b(z)+Q_Sigma(y-z)-I(y)>=0,
    V(z)=sup_y[I(y)-Q_Sigma(y-z)]<=b(z),
    Delta(z)=b(z)-V(z)>=0.                            (R4)

At every positive source, Delta(z)<=G(y,z). These are static costs on
one actual prior, not a physical pair history.

## 2. A global lower bound for the exact partition function

There are fixed-stage constants such that for every output y,

    Z_y>=c p^Q exp[-I(y)/p-C(1+|y|^2)].               (R5)

To prove this, choose a fixed source point where u>=u_*. Then
I(y)<=C(1+|y|^2). A minimizer z_y exists in the fixed compact support
and has b(z_y)<=C(1+|y|^2), hence
u_y:=u(z_y)>=exp[-C(1+|y|^2)]. Near z_y the fixed Lipschitz bound
for u permits a radius

    r_y=c_1 p u_y/(1+|y|+Lip u).

Choose c_1 small. On this ball u remains positive, b changes by at
most Cp, and the quadratic cost changes by at most Cp. R1 therefore
bounds its actual mass below by c r_y^Q. The logarithms of u_y and
1+|y| are absorbed by C(1+|y|^2), proving R5. No lower mass estimate
at an unbounded center was used: all centers z_y lie in the fixed
native support. The Gaussian normalizing factor is absent from Z_y
and cancels exactly when passing from A to this partition.

## 3. Honest Gaussian tails under the old Euler joint

For 0<lambda<1/2, the exact same-prior Holder argument gives

    int exp(lambda p|Gamma^(-1/2)(y-z)|^2)dPi
                              <=(1-2lambda)^(-np/2). (R6)

Indeed, with g=exp(-b/p)<=1,
K[g exp(lambda p|xi|^2)]<=A^(1-p)[K(g exp(lambda|xi|^2))]^p.
Multiply by R^(p-1), integrate, and apply Holder again. This is the
same GMC37 identity used with the original Euler source, not an
ordinary conditional-Gaussian substitution. Here
`p|Gamma^(-1/2)(y-z)|^2=|Sigma^(-1/2)(y-z)|^2`.
Because every colored source z lies in a fixed compact, R6 implies

    int exp(c_2|y|^2)dPi<=C,   int(1+|y|^2)dPi<=C.    (R7)

The unweighted physical law need not have exponential phase tails.
R7 belongs to this precise Euler joint only.

## 4. Full, untruncated cost and entropy

Nonnegativity of the probability relative entropy of Q_y with
respect to mu_p gives

    Ent(Q_y||mu_p)
        =-E_(Q_y)[b+Q_Sigma(y-.)]/p-log Z_y>=0.

Thus R5 implies

    E_(Q_y) G <=-p log Z_y-I(y)
                    <=C p[log(e/p)+1+|y|^2].         (R8)

The energy and entropy are finite at fixed y by exponential damping
of b and the compact colored support. Truncated-log passage gives
the same formulas at zeros. Integrating R8 against the actual output
marginal and using R7 proves

    int G dPi <=C_stage p log(e/p),
    int Delta C dmu_p <=C_stage p log(e/p).           (R9)

Nothing has been discarded outside a fixed output ball. In particular
R9 is stronger than merely a compact Laplace-principle estimate.
The same calculation also gives
`int P R^p Ent(Q_y||mu_p)dy<=C_stage log(e/p)`.

## 5. Exponential cost tail and all fixed moments

For delta>=C_0 p, R3-R5 first give the conditional estimate

    Q_y(G>=delta)<=C p^(-Q)exp[-delta/p+C(1+|y|^2)].

Split outputs at `|y|^2<=c_3 delta/p`, taking c_3 sufficiently small.
On that set the last positive exponent is at most delta/(2p), after
increasing C_0. On its complement R7 gives an exponentially small
Pi mass. Consequently

    Pi{G>=delta}<=min(1,C p^(-Q)exp[-c_4 delta/p]).    (R10)

Adjusting constants covers smaller delta too. The same tail holds
for Delta under the source marginal. Integrating this tail, with
transition scale `p log(e/p)`, proves for every fixed j>0

    int G^j dPi+int Delta^j C dmu_p
                           <=C_(stage,j)[p log(e/p)]^j. (R11)

These constants may depend on the fixed native stage, time bands,
Sigma band and j. The statement is uniform over the actual selected
rows for which R1 holds.

## 6. Scope

The cost is the literal original native cost b and the same old Euler
joint. The result does not assert that its source/output pair is a
Markov history, that a posterior row is feasible at the sender, or
that a paired full stable current is small merely because G is small.
It also does not cover a noncompact positive intrinsic feature floor
without a separate support/tail argument. These restrictions remain
exactly the ones needed by the subsequent material-price and contact
transfer estimates.
