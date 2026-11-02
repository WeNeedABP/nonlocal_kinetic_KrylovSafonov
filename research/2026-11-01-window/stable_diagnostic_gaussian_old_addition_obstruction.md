# Gaussian old-denominator additions are not cap-free Fisher perturbations

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact static observation calibration; independent audit requested.
This is not an actual evolving kinetic law or a counterexample to the
target. It distinguishes an OLD-denominator addition from RFS's proved
positive RECENT addition. The Student-score estimate in DHC is unaffected.

## GOA1. A finite-cap family at fixed Gaussian covariance

Let phi_t be the centered one-dimensional Gaussian density of variance t.
Fix 0<delta<=1, let a tend to infinity, and set

    mu_a=exp(-3a^2/2) delta_0+delta_(3a)+exp(-10a^2) delta_a,
    nu_a=delta_a,       d_a=delta delta_(3a).

Thus d_a<=delta mu_a, nu_a<=exp(10a^2)mu_a, the old mass tends to one,
and the recent mass is one. Every member has a finite latent recent cap.
Write m_t=phi_t*mu_a, n_t=phi_t*nu_a, and d_t=phi_t*d_a. The regularized
relative-Fisher scalar is

    J_psi(m,n)=integral [n^2/(m+n)] |partial log(n/m)|^2.

Then at the FIXED Gaussian variance one,

    [J_psi(m_1+d_1,n_1)-J_psi(m_1,n_1)]/a
                    ->phi_1(0) log(1+delta)>0.       (GOA1)

In particular no universal bound of the form C delta(M+N) Sigma^(-1)
for this old-denominator perturbation is possible. An entropy- or
cap-dependent estimate is not refuted.

## GOA2. Exact transition-layer calculation

Put x=a+u. Relative to n_1(x)=phi_1(u), the old denominator is

    kappa_0(u)=m_1/n_1
       =exp(-2a^2)[exp(-a u)+exp(2a u)]+exp(-10a^2).

Adding d replaces exp(2au) by (1+delta)exp(2au). Ignoring only the
exponentially negligible middle atom for the moment, define

    h_0(y)=(-exp(-y)+2exp(2y))/(exp(-y)+exp(2y)),
    b=log(1+delta)/3,       h_delta(y)=h_0(y+b).

The exact relative score equals minus a h_delta(au), up to the middle
atom's exponentially small correction. On |u|<=a/4, kappa_delta and
that correction are exponentially small uniformly. On the complement,
all relative scores are bounded by 2a and the n_1 mass is exponentially
small. Consequently

    Delta J/a
       =integral phi_1(y/a)[h_0(y+b)^2-h_0(y)^2]dy+o(1).

The bracket decays exponentially at both ends and is integrable.
Its integral is b times the difference of the endpoint limits of h_0^2:

    integral [h_0(y+b)^2-h_0(y)^2]dy
         =b(4-1)=log(1+delta).

Dominated convergence proves GOA1. The asymmetry of the two remote old
atoms matters: at the posterior transition, the old score has a nonzero
offset a/2. A symmetric two-atom calibration would miss this effect.

## GOA3. The small extra-heat scale is also explicit

Define the old entropy defect

    D_a(t)=H_psi(m_t+d_t,n_t)-H_psi(m_t,n_t).

For each fixed z>=0, at t=1+z/a,

    D_a(1+z/a)->-log(1+delta) Phi(z/2),              (GOA2)

where Phi is the standard Gaussian distribution function. Indeed the
ratio of the remote right and left old densities, at x=a+u, has log

    [3a/(1+z/a)](u+z/2).

Its posterior right-atom probability therefore tends to
1_(u>-z/2). The middle old atom is negligible. The exact old-derivative
formula writes D_a(t) as

    -integral n_t log(1+d_t/m_t)
    +integral_0^1 integral d_t log(1+n_t/(m_t+lambda d_t)) dx dlambda.

The second integrand is bounded by delta n_t and tends to zero at
each fixed u, so dominated convergence pays it. The first term gives
GOA2, also at z=0.

For common added Gaussian variance q, let L_q be the common psi-entropy
loss. Hence, for q=z/a,

    L_q(m_1+d_1,n_1)-L_q(m_1,n_1)
       ->log(1+delta)[Phi(z/2)-1/2].                 (GOA3)

For every 0<z1<z2 and alpha in (0,1), bounded convergence gives

    a^(-alpha) integral_(z1/a)^(z2/a) Delta L_q dq/q^(1+alpha)
       ->log(1+delta) integral_z1^z2
                    [Phi(z/2)-1/2] dz/z^(1+alpha)>0. (GOA4)

Thus the absolute or positive-part stable integral cannot have a
cap-free bound determined by the fixed Gaussian covariance and masses.
No sign for the entire untruncated signed q integral is needed or claimed.
In particular the proposed pointwise bound
C delta(M+N)min(q/Sigma,1) is already contradicted by GOA3.

## GOA4. Placement and a valid cap-dependent replacement

Tensor all three latent measures with the same fixed velocity law and
apply the repository's fixed rational velocity observation. The observed
pair is a product, so its spatial Fisher and entropy calculations above
are unchanged. This respects the fixed velocity observation; the
calibration is in the spatial Gaussian direction. It still supplies no
actual kinetic continuation or source construction.

The natural replacement retains the actual cap. If n<=K m and
d<=delta m under a common Gaussian observation of covariance Sigma,
put r=n/m, c=d/m and A_e=e^T Sigma^(-1)e. Gaussian score Jensen gives

    J_e(m,n)<=4 K M A_e,
    integral m |partial_e c|^2<=4 delta^2 M A_e.

In DHC's exact changed-old Fisher formula, the coefficient difference
costs delta J_e; Cauchy--Schwarz pays the cross term by
C sqrt[J_e K integral m|partial c|^2]; and the square costs
C K integral m|partial c|^2. Therefore

    |Delta J_e|<=C delta K M A_e.                   (GOA5)

The entropy-defect interval has width at most delta N<=delta K M.
Integrating the Fisher estimate along heat and combining with this
width gives C delta K M min(q A_e,1). A lower-active full auxiliary
clock Gram has E A_e^(sigma/2)<=C/ell in the kinetic cone. In the
actual old Doob perturbation delta=O(ell) and K=1/h, so this OLD
heat debt is C M/h. Thus GOA does not obstruct a full-Gram, fine-spatial
heat comparison with the explicit actual cap; it rules out only the
stronger unsupported mass-only claim. The entropy/current coefficient
one remains a separate issue.

Numerical calibration, not part of the proof: for delta=1/4 and
a=4,8,16,32,64, Delta J/a was respectively approximately
0.08813072, 0.08881870, 0.08897052, 0.08900867, 0.08901821;
the proved limit is 0.0890213972. Reproduction code and output are
saved as `stable_diagnostic_gaussian_old_addition_probe.py` and
`stable_diagnostic_gaussian_old_addition_probe.json`.
