# Stable kernel relative derivatives and a relative finite-cell current error

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **SKR28**, version 2.
Version 2 adds the monotone CSP relative-current consequence; exact v1 is preserved.
Status: source-dependent auxiliary theorem and exact original-law current
calculation. Independent audit requested. The binary finite-factor
current and the unrestricted target remain open.

## 1. The precise primary-source input

Haojie Hou and Xicheng Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v2, Theorem 1.1, equations
(1.13)--(1.14), is the input:
https://arxiv.org/html/2410.18614v2

For the autonomous isotropic kinetic stable density p_h, that theorem
bounds the density below and every FIXED mixed derivative above by
constant multiples of the same profile

    N_beta(z)=(1+|z|)^(-1-beta)
                   [1+inf_(s in [0,1])|x-sv|]^(1-beta),
    beta=d+sigma>1.

Its scaling is S_h=diag(h^(1+1/sigma)I,h^(1/sigma)I).
Constants may depend on fixed derivative order and the fixed stable
amplitude. The source does not prove a kernel theorem for the original
measurable phase-dependent row. Only its autonomous constant-amplitude
case is used here.

## 2. Exact match to FRA's auxiliary kernel

FRA3.1 uses

    Fourier(K_h)=exp[-sum_(a=1,2) a_a
                         int_0^h |eta-b_a r xi|^sigma dr],
    b_2=1, a_2=lambda/4, 0<b_1<1/2, a_1=lambda b_1/4.

The fixed second factor is the source's isotropic kinetic stable
density with the x coordinate reflected. Indeed the integrated
velocity has multiplier int_0^h |eta+(h-r)xi|^sigma dr, and time
reversal of the deterministic integration variable gives the displayed
second multiplier after x reflection. Stable normalization constants
are absorbed in the fixed amplitude.

Write K_h=K_(2,h)*nu_(1,h), with nu_(1,h) a probability measure.
For D_0 w=(0,w) and D_a(h)w=(-b_a h w,w), every fixed product of k
unit directional derivatives satisfies

    |D_(D_a e1)...D_(D_a ek) K_(2,h)(z)|
                      <=C_k kappa_h^k K_(2,h)(z),
    kappa_h=h^(-1/sigma).                              (SKR1)

Mixed choices of a are also allowed. The h in the spatial component
of D_a cancels the additional h^(-1) spatial derivative scale.
Convolution with nu_(1,h) preserves SKR1 pointwise, so the same bound
holds for K_h, uniformly as b_1 decreases to zero.

No quantitative growth estimate for C_k as k tends to infinity is
deduced from the cited fixed-order theorem.

## 3. Translation domination, including every latent source

Both |z| and inf_s|x-sv| are Lipschitz in z, with structural constants.
The displayed profile therefore obeys

    N_beta(z-a)<=C(1+|a|)^(2beta)N_beta(z).

The source upper/lower estimates and scaling give, after the same
convolution argument,

    K_h(z-D_a(h)w)
        <=C(1+kappa_h|w|)^M K_h(z),
    M=2(d+sigma).                                    (SKR2)

The first-derivative version of SKR1 also gives the local, sharper
ratio exp(C kappa_h|w|). Combining the derivative bound at the shifted
point with SKR2 gives

    |D^k K_h(z-D_a(h)w)|
       <=C_k kappa_h^k(1+kappa_h|w|)^M K_h(z).         (SKR3)

The directions D^k in SKR3 are the declared FRA directions from
section 2, not an arbitrary free-chart direction of size t/h.

Let mu_i be any two finite positive original-color measures, and put
P_i=K_h*mu_i. For any nonnegative output functions beta_i whose
unshifted pairing is finite,

    W_beta=sum_i int beta_i P_i,

SKR3 gives the exact relative domination

    sum_i int mu_i(dz) int beta_i(y)
            |D^k K_h(y-z-D_a(h)w)|dy
       <=C_k kappa_h^k(1+kappa_h|w|)^M W_beta.         (SKR4)

This includes arbitrary small original color masses and does not
require an original phase density or moment. For a nonnegative
degree-one Euler gradient, W_beta is exactly its entropy E.

In particular, for R_p=P[u(1-u)]^p, 0<p<=1/2, the unshifted SKR4
improves ESD8 on this SPECIFIC kernel to C_k kappa_h^k E, with no
logarithmic or reciprocal-p loss. It also provides the shifted-law
comparison that ESD alone explicitly does not claim.

## 4. An exact relative finite-cell error for binary powers

Fix the ORIGINAL latent measures mu_i and their original even row
q(z,w) in [lambda,Lambda]. Let beta=DR_p(P). In the current formulas
below, no new law is run.

Choose a fixed even partition into relative cells E_j, with diameter
at most epsilon times their mark radius, and define the literal
nu-weighted sender averages

    q_j(z)=nu(E_j)^(-1) int_(E_j) q(z,w)nu(dw).

Use a lambda/2 baseline. At observation h activate whole cells between
the lower radius r_h=tau^(1/(2-sigma))/kappa_h and the upper radius
B/kappa_h, allowing fixed factor enlargements at their boundary shells.
All active sender coefficients q_j-lambda/2 are nonnegative. Define

    qhat_h=lambda/2+
         sum_(active j)(q_j-lambda/2)1_(E_j).

The complete fixed dictionary may cover a declared observation interval;
its h mask acts only in the mark feature. The q_j are not refitted to h.

Let J_q be the full first-variation jump current for R_p, with generator
normalization (1/2) integral delta_w^2 nu. At finite annular cutoffs,

    J_q >=J_qhat_h
       -C kappa_h^sigma
            [tau+epsilon B^(M+1-sigma)+p B^(-sigma)] E. (SKR5)

The constants are structural and independent of p in (0,1/2].
A safe choice B>=2 is understood.

### 4.1 Active cells

For eta=kappa_h|w|, differentiation of the paired kernel gives

    |gradient_w delta_w^2 K_h(z)|
       <=C kappa_h min(eta,1)(1+eta)^M K_h(z).

For eta<=1 this uses a second derivative and the local translation
ratio; for eta>1 it uses the first derivative at the two receivers.
Exact cell averaging cancels the constant representative kernel.
The relative cell error is consequently bounded pointwise by
C epsilon eta min(eta,1)(1+eta)^M K_h(z).

Integrating against nu and then beta_i mu_i gives
C epsilon kappa_h^sigma B^(M+1-sigma) E.
The small eta integral is finite because sigma<2.

### 4.2 Inner marks

The paired second-derivative bound is
|delta_w^2 K_h|<=C kappa_h^2 |w|^2 K_h for eta<=1.
The omitted core is therefore bounded absolutely by
C kappa_h^2 r_h^(2-sigma) E=C tau kappa_h^sigma E.

### 4.3 True outer marks and their sign

The outer residual row is q-lambda/2, which stays in
[lambda/2,Lambda-lambda/2]. For each fixed mark its observed colored
rates A_i remain in that same positive interval. Homogeneous concavity
at the actual receiving output gives

    J_w >=int [R_p(A0P0,A1P1)-DR_p(P).(A0P0,A1P1)].

Writing Abar=u0 A0+u1 A1, the bracket divided by R_p is

    Abar[(A0 A1/Abar^2)^p-1]
                       -p(A0+A1-2Abar).

The inequality exp(p x)>=1+p x and the fixed positive bounds on A_i
give a lower bound -C p. Thus the complete true outer residual
current is at least -C p nu(|w|>=cB/kappa_h) E, proving the last
term of SKR5. The true receiving gain is retained. A lambda baseline
would leave a possibly zero residual and would not justify this
same contrast-uniform O(p) argument.

## 5. Monotone CSP extension

The active and inner proofs only use beta_i>=0 and its unshifted
Euler pairing W_beta. For CSP28's monotone repair on a declared
fixed density ceiling P<=M_den, the exact Euler defect satisfies

    W_beta=int sum beta_i P_i
           =E_CSP-int Delta(P0,P1),
    0<=W_beta<=E_CSP.

For the omitted outer residual q-lambda/2, the actual receiving
contribution is nonnegative because beta_i>=0. The outgoing term
is at most U W_beta, where U=Lambda-lambda/2. Thus its full outer
current is at least -C kappa_h^sigma B^(-sigma) E_CSP.
Consequently the same original-law finite-cell calculation gives

    J_q,CSP>=J_qhat_h,CSP
       -C kappa_h^sigma
          [tau+epsilon B^(M+1-sigma)+B^(-sigma)]E_CSP. (SKR6)

There is no small-p factor in this CSP outer estimate. No homogeneity
of CSP is asserted: its exact positive Euler defect is precisely why
W_beta is at most, rather than equal to, E_CSP. The monotone ceiling
is a hypothesis at the actual unshifted output, not a bound on each
latent density or on a separately refitted receiving experiment.

## 6. Full-mark and use-point scope

SKR5 is first proved with finite annuli. Its inner and active errors
are absolutely integrable. The negative part of the COMPLETE outer
residual current is integrable by section 4.3. Hence the combined
difference has the displayed lower bound in the full-annulus limit.
If the individual currents are separately finite, it is their
ordinary difference. No subtraction of two positive infinities is
being asserted for arbitrary input measures.

The polynomial translation bound alone cannot be integrated
absolutely over every large mark: M>sigma. That is precisely why
section 4.3 keeps the true incoming gain and uses concavity.

This is a relative observed-source estimate. It does not establish
PEA's missing signed binary current, change its auxiliary geometry,
or prove a native receiving trace. Its useful improvement is that
fixed-order auxiliary derivatives and active source errors are now
paid by the actual Euler risk itself, without an output floor.

Internal use-points: FRA3.1--3.4; ESD28 v1
711677a18aa78f1069084084b028de2901456a93; PCE28 v1
559287ad7c3006b25da1517bcbae6aab5bd2a8d1; GFC/RBD's homogeneous
large-mark tangent argument, reconstructed above.

Fixed project deadline: 2026-11-18 04:39:15 UTC.

Exact v1 is preserved in ../versions/product_stable_kernel_relative_derivatives_and_cell_current_v1.md,
blob 0041c3e48b3fb1de4310c118923bb1633e7ee835.
