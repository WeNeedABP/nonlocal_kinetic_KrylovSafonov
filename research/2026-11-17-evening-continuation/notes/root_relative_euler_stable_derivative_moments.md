# Relative Euler-weighted stable derivative moments without a risk floor

Date: 2026-11-18 UTC. Author: /root.
Identifier: **ESD28**, version 1.
Status: proposed complete auxiliary weighted derivative lemma. Independent
audit requested. This is an UNSHIFTED observation identity; it does not
bound a shifted receiving weight or establish the signed binary current.

## 1. Actual positive populations and the complete Euler gradient

Let mu_0,mu_1 be finite positive phase measures with total mass m<=1.
Let K_h be FRA/PEA's two-oblique stable probability kernel of order
0<sigma<2, retaining its fixed second family. The first leg may tend
to zero. Set P_i=K_h*mu_i, P=P0+P1, u_i=P_i/P, and, for 0<p<=1/2,

    R(P0,P1)=P (u0 u1)^p,
    beta_i=partial_(P_i) R,
    E=int R dy.

If a color has zero mass the assertions have their zero-risk limiting
meaning. Otherwise the kernel is positive and the Euler derivatives are
ordinary nonnegative functions. Exact homogeneity and the critical moment
calculation of EGE28 give

    sum_i P_i beta_i=R,
    int sum_i P_i beta_i^(1/(1-p)) dy <=2m.          (ESD1)

No denominator lower bound, phase density, phase moment or support bound
is imposed. The probability representation below keeps the SAME original
color and latent measure, with independent auxiliary covariance and noise.

## 2. A general weighted-tail estimate

Let a probability space carry X>=0 and H>=0. Suppose

    E_prob X=e>0,
    E_prob X^(1/(1-p))<=2,
    P(H>t)<=A exp[-c t^a], t>=0,                   (ESD2)

where A>=1,c>0,a>0 are fixed. Then

    E_prob[X H]
       <=C_(A,c,a) e [1+p^(-1)log(2/e)]^(1/a),     (ESD3)

provided 0<e<=1. The constant is uniform for 0<p<=1/2.

Proof. Holder gives

    E_prob[X 1_(H>t)]
       <=min(e,2 A^p exp[-cp t^a]).                 (ESD4)

Integrate this tail in t. Choose T so cp T^a is a sufficiently large
multiple of log(2/e), with a larger constant accommodating A. The part
t<=T is at most eT. For t>=T, substitute z=cp t^a in the exponential
tail. The elementary incomplete-gamma bound

    int_b^infinity z^(1/a-1)e^(-z) dz
                  <=C_a e^(-b/2), b>=1,

and the larger multiple in T show that the remaining part is at most
C_a e p^(-1/a). This is absorbed by the right side of ESD3. This proof
uses the CRITICAL POSITIVE MOMENT, not relative entropy alone. If a<1,
finite relative entropy by itself would not control E[XH] in this way.

## 3. Gaussian-mixture derivative envelopes have stretched-exponential tails

Use the kinetic dilation S_h from EWR28. In unit coordinates the kernel
is a mixture of Gaussians with covariance C=C2+C1. The fixed second
family gives

    C >= c min(S1,S2) I,

where S1,S2 are independent positive sigma/2-stable clock masses on two
separated time intervals. Their exact inverse-moment formula is

    E S_l^(-q)
      =Gamma(2q/sigma)/[(sigma/2)Gamma(q)] c_l^(-2q/sigma).

Consequently, for q>=1,

    || ||C^(-1/2)|| ||_(L^q)
                   <=C q^(1/sigma-1/2).             (ESD5)

The constants are independent of the first leg because C>=C2. With G
a standard Gaussian independent of C, every fixed k-th directional
Gaussian derivative in unit-bounded directions is dominated, after
division by its Gaussian density, by

    H_k(C,G)=C_k ||C^(-1/2)||^k (1+|G|^k).

Gaussian moments, ESD5 and independence give

    ||H_k||_(L^q)<=C_k q^(k/sigma), q>=1.           (ESD6)

Markov's inequality with integer q comparable to t^(sigma/k), or the
exponential power-series test, yields

    P(H_k>t)<=A_k exp[-c_k t^(sigma/k)], t>=0.      (ESD7)

Here k is fixed; constants may depend on k,d,sigma and the fixed second
leg. This does not assert a uniform constant as k tends to infinity.
For physical injection directions D0=(0,I), kinetic scaling contributes
kappa_h^k with kappa_h=h^(-1/sigma), up to a fixed structural constant.
The same applies to any declared directions whose S_h-normalized norm
is at most C kappa_h.

## 4. The relative weighted derivative estimate

Normalize the disjoint union of the two latent populations by m, and
sample C,G independently. Put Y=Z+S_h C^(1/2)G and X=beta_I(Y).
The output law on color i is P_i/m. Thus ESD1 gives

    E_prob X=E/m=:e,
    E_prob X^(1/(1-p))<=2.

The absolute derivative of the mixture is bounded by the mixture of
the absolute Gaussian derivative. Apply ESD3 to H_k and ESD7, then
multiply by m kappa_h^k. For every fixed integer k>=1,

    sum_i int mu_i(dZ) int beta_i(y)
             |D_(L e1)...D_(L ek) K_h(y-Z)| dy
       <=C_k kappa_h^k E
                    [1+p^(-1)log(2m/E)]^(k/sigma). (ESD8)

The total mass bound gives e<=4^(-p)<=1, so the tail lemma applies.
At k=0 the corresponding unsigned pairing is EXACTLY E by Euler's
identity. Formula ESD8 is uniform in the original color masses, in the
observation floor, and in the first oblique leg.

For a deterministic Gaussian covariance with the same directional scale,
the Gaussian envelope has exponent a=2/k, so the power k/sigma in ESD8
is replaced by k/2. This comparison also identifies the extra stable
inverse-clock cost explicitly.

## 5. Precise use-point and limitation

ESD8 bounds the absolute derivative kernel with the Euler gradient of
the ACTUAL unshifted observation. It is stronger than a global Holder
bound that replaces the risk E by E^(1-p), and remains meaningful as
E tends to zero. It is useful for a covariance derivative or a genuine
unshifted Taylor coefficient.

It does NOT say that beta_i evaluated at y has the same critical moment
under K_h(y-Z-Lw) for a nonzero physical mark w. A Taylor remainder
containing intermediate shifted kernels needs a separate shifted-law
argument. Likewise, the absolute derivative bound is not a sign for
CAC28's covariance pairing. No source-to-receiver domination or complete
physical/copy/time current has been inserted without proof.

Sources reconstructed at the precise use-points: EGE28 v1,
`32b8f595131a6c3a2f670c681406d44cdedff045`; MOM28 v1,
`ce55e32a8b50e593893916261fbb5f8dfbb0be6f`; EWR28 v2,
`387989a2fc5d9c5fca1d5302bcd87f450345bf3a`.
Fixed project deadline: 2026-11-18 04:39:15 UTC.
