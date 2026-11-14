# Product Cantor joint phase-color diagnostic and scope

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **JCM**, version 1.
Status: reproducible numerical countercalibration only; no certified bound.

SAC settles labels depending only on velocity for the self-similar product
model. This separate probe permits one binary coefficient to depend on
BOTH spatial and velocity prefix digits. It asks whether increasing
spatial label complexity immediately exposes growth hidden by SMT's
martingale-tail estimate. The modest common-floor comparison found no
such growth mechanism. It does not decide whether that tail loss is sharp.

## 1. One underlying prior and one label across all ages

Use sigma=1, kappa_0=1, kappa_1=2, and a period-one output. For base
b=3 or b=4 let

    C_b^0=(b-1)/2 sum_(k>=1) epsilon_k b^(-k),

where the epsilon_k are independent fair signs. The FULL spatial and
velocity priors are the independent infinite Cantor laws

    X=0.5+0.4 C_b^0,       V=0.4 C_b^0,

using independent copies. Their supports are [0.3,0.7] and [-0.2,0.2].
The coefficient c is constant on each rectangle formed by n_x spatial
prefix digits and n_v velocity prefix digits. Each of its 2^(n_x+n_v)
values is zero or one. It is ONE fixed vector for the complete age and
amplitude integration, not a label selected at each h.

The remaining infinite Cantor tails are included through their exact
characteristic-function product, up to the explicit numerical truncation
below. Thus the modeled prior is not merely a collection of atomic prefix
centers. This distinction matters: an atomic prior would not itself obey
ACP's all-scale anti-concentration statement. ACP applies to the infinite
product Cantor model used here, independently of its bounded label.

At a fixed finite prefix, positive stable noise makes the same experiment
continuous under weak approximation of the prior. Each finite cylinder
label can also be extended to a smooth bounded phase function by putting
constant plateaus around its finitely many separated support rectangles.
Sufficiently small compact convolution of the two Cantor marginals stays
inside these plateaus, and ACP retains uniform all-scale likelihood
spread. These observations clarify the model's scope; the numerical
quadrature is not promoted to a rigorous smooth-prior inequality.

## 2. Exact matrix to be approximated

Let there be n equally weighted prefix rectangles, with centers (x_j,v_j).
At age h, the density conditional on rectangle j is the translate by
x_j+h v_j of one common residual kernel. On the unit circle its Fourier
coefficient at integer frequency k is

    phi_b(0.4 b^(-n_x) 2pi k)
      phi_b(0.4 h b^(-n_v) 2pi k) exp(-kappa h^2 |2pi k|),

where

    phi_b(t)=product_(l>=1) cos((b-1)t/(2b^l)).

Write these conditional densities as p_j and p=n^(-1)sum_j p_j. For a
coefficient vector c the quadratic potential is exactly

    V(c)=c^T G c,
    G_(ij)=n^(-2) int_circle p_i(y)p_j(y)/p(y)dy.      (JCM1)

The code integrates the difference of these matrices against dh/h.
Stable data processing makes its exact value A positive semidefinite
and A times the constant vector zero. For binary c, writing s=2c-1
therefore gives the exact spectral bound

    c^T A c=(1/4)s^T A s<=n lambda_max(A)/4.          (JCM2)

Both the found binary value and the numerical spectral bound are
reported. The latter bounds the finite-dimensional binary search only
for the numerical matrix; it is not a certified bound on the continuum
quadrature. A local color search is not claimed to find the true optimum.

## 3. Reproducible quadrature and search

The authoritative code is `product_cantor_joint_color_matrix_probe.py`.
The normal run uses 20 Gauss--Legendre nodes in each logarithmic band,
with band width at most log(b). At each sampled h, it uses a power-of-two
periodic spatial grid of size at least max(1024,8/h^2). The Fourier
multiplier is the full Cauchy multiplier above. The Cantor product stops
when the next largest cosine argument is below 1e-10, with a conservative
maximum of 100 factors. Fourier truncation, trapezoidal spatial
quadrature, and log-age quadrature are all numerical approximations.

The search starts from signs of the largest eight numerical eigenvectors
and 64 independent random sign vectors. Its fixed seed is
20261114+100*b+10*n_x+n_v. Each start performs at most 4n single-coordinate
improvements. Its final color vector remains fixed across every age and
amplitude. The full matrices, all selected colors, prefix centers,
normalization diagnostics, and parameters are saved in the results JSON.

Within a base, ALL label dimensions use the SAME age range. For b=3 it is
[3^(-4),0.12]; for b=4 it is [4^(-3),0.12]. This avoids interpreting a
longer age interval as evidence of increasing label complexity. An initial
pilot with depth-dependent lower endpoints was not used for comparison;
the saved final results are the common-floor runs.

## 4. Material output and limited refinement

| Base | Spatial digits | Velocity digits | Label cells | Found binary gap | Numerical spectral bound |
|---|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | 16 | 0.0559227682444 | 0.0571965234518 |
| 3 | 3 | 2 | 32 | 0.0702284177769 | 0.0725540172106 |
| 3 | 4 | 2 | 64 | 0.0742787478061 | 0.0876730183495 |
| 3 | 3 | 3 | 64 | 0.0702284177769 | 0.0729699392550 |
| 4 | 2 | 2 | 16 | 0.0727461537784 | 0.0736423530714 |
| 4 | 3 | 2 | 32 | 0.0886493830304 | 0.0898798140977 |

The most complex spatial-label case for each base was recomputed using
40 log-band nodes and grid size at least max(1024,12/h^2). Its ORIGINAL
selected color vector was kept for the comparison:

| Case (base,n_x,n_v) | Original value | Refined same-color value | Absolute change |
|---|---:|---:|---:|
| (3,4,2) | 0.07427874780605095 | 0.07427874773976817 | 6.63e-11 |
| (4,3,2) | 0.08864938303043375 | 0.08864937753691489 | 5.49e-9 |

The base-3 maximum spatial grid was 65536 in the main run. Main-run
conditional kernel normalization errors were at most 4.5e-16; all computed
kernels were positive (minimum greater than 4.79e-4, including refinement), so the roundoff
clipping instruction was inactive. Constant-vector residuals were below
1.8e-17 and the smallest eigenvalues were within 6e-18 of zero. These are
internal consistency checks, not rigorous tail or quadrature certificates.
The refinement resolves the concrete discretization concern for these
two reported colors; no broad additional grid search was undertaken.

Reproduce the two saved runs from the repository root with

    OPENBLAS_NUM_THREADS=2 python research/2026-11-14-continuation/notes/product_cantor_joint_color_matrix_probe.py
    OPENBLAS_NUM_THREADS=2 python research/2026-11-14-continuation/notes/product_cantor_joint_color_matrix_probe.py --refine

## 5. Periodic, real, and native scope

The output in the numerical experiment is reduced modulo one. At every
tested h<=0.12 the noiseless real output lies in [0.276,0.724], a fixed
positive distance from the endpoints. A real Cauchy noise of scale
kappa h^2 leaves [0,1] with probability at most C kappa h^2. Coupling the
real and periodized observations and using the bounded quadratic
perspective therefore gives an age-integrated discrepancy at most
C int_0^(0.12) h^2 dh/h, uniformly in the lower age cutoff and in every
bounded color vector. This would preserve a genuine divergent-growth
conclusion if one were proved. It does not identify the small finite
numerical values with the corresponding real-line values.

The displayed finite tests reveal no growth mechanism beyond a modest
change in the numerical O(0.1) scale. They do NOT prove a uniform
infinite-prefix amplitude bound, prove SMT's martingale-tail cost sharp,
or give a counterexample under all-scale KLP. SCT separately proves
o(log cutoff) for each fixed label, by mathematics rather than these
computations. Uniform boundedness for arbitrary bounded phase labels,
or an actual native-law transfer, remains unresolved.

Exact artifacts:

- Code `product_cantor_joint_color_matrix_probe.py`,
  `2426d630ff58227b6fa254f254774573f7477f80`.
- Main output `product_cantor_joint_color_matrix_probe_results.json`,
  `cb9c75194a87a998a2cab0a1efb390347afbb1a5`.
- Refinement `product_cantor_joint_color_matrix_probe_refinement.json`,
  `2aa36e6b037cd2ef6da1cebb5405fd764d9d1e82`.

Related exact sources: ACP `d84134762ced1ab9b6e4ea7f1757e5dbb52faf50`;
SAC `db3b43fa486703db4441ba5622aa88b66d6ad825`;
SMT `84fb78795e74c6a8254fd4b95bbaf190688b0ddb`;
SCT `429d6a11ce327f1a49dc8e08aefae0efd33abb5d`.
Root authorized this narrow jointly colored comparison after its
separate velocity-bit Cantor diagnostic. No native claim was authorized
by the numerical evidence, and none is made here.
