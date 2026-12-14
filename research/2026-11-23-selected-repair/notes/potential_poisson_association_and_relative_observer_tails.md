# Poisson association gives relative control of bad observer amplitudes

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PAT37**.
Status: proved annealed risk comparison and relative observer-tail
localization; independent audit requested. No estimate of the remaining
weighted-kernel mixed current is asserted.

## 1. Sources and the specific monotone envelope

Read USP37, `066544f4eded3babe505acc900ebde741d4d5edb`, and its audit
`b8c49ba7be0d5e64522b74b7d201182e1478298c`; EAM37,
`6310333648762c0d8f04c90a8b4b7fed6f3e59bc`, and its audit
`d67d1799976c17bfd507d7a5a25892e9234c7f4c`; CFC35,
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`; and the actual RTO35
observer `b892602da21bb595d11a16dc13a3cc885e57455c`.

Fix t<T and the actual prior and source features, all independent of
the realized observer N. Every observer parameter, including its
positive intensity and own-time cap, remains fixed structurally.
Write beta_s=sigma/2 and h_u=T-u. USP bounds the universal potential,
at every displacement and every declared cutoff, by

    B_N(t)=C int_t^T h_u^(-1)
       min(g_u^beta_s,
          [h_u/(u-t)]^(b_0/sigma) g_u^(beta_s-b_0/2))du. (A1)

Here 0<b_0<sigma. This scalar envelope is NOT the phase-dependent
potential P_N(t,e); their monotonicity properties must be distinguished.

Adding any future Poisson variance mark increases each covariance
whose future contains that mark in positive-semidefinite order. Matrix
inversion reverses that order. The scalar normalized directional
inverse block g_u is therefore nonincreasing under mark addition.
Both powers of g_u in A1 have positive exponent. Their minimum is
increasing as a function of g_u. Hence

    N<=N'  implies  g_t(N')<=g_t(N), B_(N')(t)<=B_N(t).  (A2)

The fixed deterministic age factors do not alter this statement.
The coefficient c_u in USP's affine projection is absent from A1;
no unsupported monotonicity of that ratio or of P_N(t,e) is used.

## 2. A class of admissible Gaussian risks

Let J(K) be either the nonnegative exponential Jensen gap of WCC,
with its actual old minimizing decision, or the quadratic Bayes risk
of QRC. More generally the following proof applies to a nonnegative
variational observation risk

    J(k)=inf_r int mu(dz)int k(y-z) ell(z,r(y))dy,
    ell>=0,                                             (A3)

whenever a common extra Gaussian convolution cannot decrease the
risk. The two named risks have exactly this data-processing property:
one can realize the receiving output by adding independent Gaussian
noise to the previous output, and conditional minimization after
discarding information cannot improve the risk.

They are bounded in the present compact feature bands. Thus, writing
J_K(N)=J(K_(Gamma_t(N))), adding a Poisson mark gives

    J_K(N')>=J_K(N).                                    (A4)

This is a monotonicity statement for the Gaussian risk. It is not
asserted for J(K exp(-gamma P)), whose multiplier also changes when
future marks are added.

## 3. Association and the actual averaged weighted risk

Increasing functionals of a Poisson point measure are positively
associated. An increasing and a decreasing functional are negatively
associated when their product is integrable. This is the same Poisson
association used in CFC. It follows first for independent counts on
finitely many disjoint cells by the elementary product-measure
inequality, then for the full point measure by bounded approximation;
truncation and the stated moments permit the nonnegative unbounded
factors used below.

Set k_N=K_Gamma exp(-gamma P_N^epsilon), gamma>=0 fixed. The
nonnegative loss in A3 and 0<=P_N^epsilon<=B_N give, pathwise,

    exp(-gamma B_N)J_K <= J(k_N) <= J_K.                 (A5)

By A2, exp(-gamma B_N) is increasing in N, just like J_K. Therefore

    c_gamma E J_K <= E J(k_N) <= E J_K,
    c_gamma=E exp(-gamma B_N)>=exp(-gamma E B_N)>0.       (A6)

All constants are uniform in t and the cutoff because USP gives a
uniform first moment of B_N. This strengthens a coarse-event
intersection argument to a RELATIVE comparison for every prior and
source feature pair at that time. It does not assume independence
of B_N and Gamma or independence of the Euler decision and N.

EAM also makes the normalized kernel Kcal_N=k_N/m_N legal, where
m_N=int k_N. Since exp(-gamma B_N)<=m_N<=1 and the risk is
homogeneous in its kernel,

    J(k_N)<=J(Kcal_N)<=exp(gamma B_N)J_K.

The upper multiplier is decreasing in N. Negative association and
EAM's finite exponential moments consequently give

    c_gamma E J_K <= E J(Kcal_N)
                       <=C_gamma E J_K,
    C_gamma=E exp(gamma B_N)<infinity.                   (A7)

This comparison does not turn the actual normalized covariance copy
into an ordinary common convolution.

## 4. Relative localization on a bad-amplitude event

For fixed p,lambda>=0 and M>=0 define

    Z_(M,p,lambda)(N)
        =1_(B_N>M) g_t^p exp(lambda B_N).                (A8)

Every factor is nonnegative and decreasing in N, so their product
is decreasing. Negative association with A4 proves the exact bound

    E[Z_(M,p,lambda) J_K]
                       <= E[Z_(M,p,lambda)] E[J_K].     (A9)

EAM supplies the uniform stretched-exponential tail
`P(B_N>M)<=C exp(-c M^(1/(1-beta_s)))`, after a bounded adjustment
for small M. It also supplies every fixed exponential moment of B_N;
CFC supplies every fixed moment of g_t. Holder's inequality therefore
gives, for fixed p,lambda,

    E[1_(B_N>M) g_t^p exp(lambda B_N)]
       <=C_(p,lambda) exp(-c_(p,lambda) M^(1/(1-beta_s))). (A10)

For example apply Holder separately to the indicator, g_t^p and
exp(lambda B_N), with fixed exponents; the latter two norms are
finite uniformly in t. No temporal independence is involved.

Combining A6, A9 and A10 yields the relative estimate

    E[1_(B_N>M) g_t^p exp(lambda B_N) J_K]
       <= C_(gamma,p,lambda)
          exp(-c_(p,lambda) M^(1/(1-beta_s))) E[J(k_N)]. (A11)

The same right-side form holds with normalized J(Kcal_N), since it
is no smaller than J(k_N). In particular, multiplying p=beta_s by
h^(-1) gives a small relative coefficient for a displayed bad-observer
term of the form `kappa_t^sigma exp(lambda B_N) J_K`.

## 5. Exact limit of what has been gained

A11 is relative risk control, not merely an absolute total-variation
bound. It remains useful even when the risk itself is very small.
However an adverse current must FIRST be bounded by the displayed
monotone envelope times J_K before A11 can be invoked. The exact
mixed receiving expression in WCC contains phase-dependent increments
of P_N and the true copy. No such domination is proved here.

In particular, an arbitrary bad event involving the affine ratio c_u,
a posterior, or a phase derivative of P_N need not be decreasing in
N. Nor does A11 authorize multiplication by an uncontrolled random
factor such as exp(B_N g_t). EAM gives fixed exponential moments of
B_N, not exponential moments of every product with inverse covariance.

The result is a rigorous mechanism for localizing an already identified
bad-observer contribution while preserving a relative risk bound. It
does not remove the selected-current, receiving-product or native-law
obligations left open by WCC and QRC.
