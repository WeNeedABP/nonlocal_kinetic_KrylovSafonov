# A one-sided payment of the future Gaussian current

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact signed current bound for the natural-cutoff future clock;
independent audit requested. The rational/Student spatial current
remains unpaid. In particular this does not prove FCC2.

## SGC1. Exact sign and square completion

Observe one positive pair through a fixed velocity Student background
of scale R, an optional independent spatial Student background, and
an independent Gaussian with covariance

    Sigma=[[A2,-A1],[-A1,A0]],
    A_j=tau sum q a^j theta theta^T, 0<a<ell.

Alternatively use a full-phase Student with matrix
diag(S^2 I,R^2 I); it has the same uniform velocity score bound.
The two latent populations, including actual terminal-Doob weights,
may depend on the retained time/q clock. They must not depend on
the independent observation Gaussian or Student noise. Write n=r m,
N=int n, and define the regularized relative Fisher block matrix

    J=int m/(1+r) grad r tensor grad r.

All observed positive populations have bounded velocity score C_d/R.
Consequently J_vv<=C_d N R^(-2) I, with no entropy or ratio-cap
factor. This follows from |grad_v r|<=C_d r/R and r^2/(1+r)<=r.

The Gaussian first-noise-moment identity gives

    Z_G,n-r Z_G,m=-m(Sigma_vx grad_x r+Sigma_vv grad_v r).

The Gaussian contribution to the physical spatial transport current
is therefore exactly

    P_G=-tr(A1 J_xx)+tr(A0 J_vx).                  (SGC1)

The minus sign of the xx term is essential. For arbitrary vectors
u,w and A1>0,

 -u^T A1 u+u^T A0 w
           <=(1/4)w^T A0 A1^(-1) A0 w.

Integrating this square completion yields

    P_G<=(1/4)tr[A0 A1^(-1) A0 J_vv]
       <=C_d N R^(-2) tr(A0 A1^(-1) A0).           (SGC2)

No spatial-score bound, absolute value of P_G, or inverse spatial
Gram appears. Negative Gaussian current is favorable for this
one-sided upper bound. If A1 is singular, the same formula uses
its pseudoinverse when range(A0) is contained in range(A1), which
holds for a finite clock with strictly positive ages. The full
nondegenerate angular clock has A1>0 almost surely.

## SGC2. The natural cutoff pays the matrix ratio for every sigma<2

Let alpha=sigma/2 in (0,1), and take one retained clock with intensity

    c da dq/q^(1+alpha) dvarsigma(theta),
    0<a<ell, 0<q<=Q0 ell^(1/alpha),

where the angular measure contains fixed positive mass in small caps
about a spanning set of directions. Isotropic Gaussian clocks are
the scalar-matrix special case. Change variables
a=ell u and q=ell^(1/alpha) z. The transformed Poisson intensity
and cutoff 0<z<=Q0 are independent of ell, and

    A0=tau ell^(1/alpha) M0,
    A1=tau ell^(1+1/alpha) M1.

Thus

 E tr(A0 A1^(-1) A0)
    =tau ell^(1/alpha-1) E tr(M0 M1^(-1) M0)
    <=C tau ell^(2/sigma-1).                      (SGC3)

Here is a direct finiteness proof for the constant. The bounded-z
clock has finite moments of every positive order for tr(M0).
Restrict M1 to u in [1/2,1] and to the finitely many spanning angular
caps. Its smallest eigenvalue is bounded below by c min_i T_i,
where T_i is the total z mass in cap i and that time interval.
For every such positive truncated stable subordinator,

 E exp(-lambda T_i)
  =exp[-c_i int_0^Q0 (1-exp(-lambda z)) z^(-1-alpha)dz]
  <=C exp(-c lambda^alpha)  for lambda>=1.

The Mellin integral for x^(-p) therefore gives all negative moments
of T_i and of lambda_min(M1). Cauchy--Schwarz applied to
tr(M0 M1^(-1)M0)<=lambda_min(M1)^(-1)(tr M0)^2
proves the finite constant in SGC3. No independence of M0 and M1 is
needed.

For cutoffs chosen before good lags, Q=Q0 a_j^(2/sigma) and
ell_j in [a_j,2a_j], the same estimate holds with uniform constants
by comparable rescaling. All cutoffs may be restrictions of one
master selected B channel; the physical law and A source are fixed.

## SGC3. Actual terminal-Doob scope and current separation

For the actual future-only pair, conditional recent mass is uniformly
bounded: the old current recent mass is independent of the future
clock, and the future birth value is bounded by the compensator rate
times min(ell/h,1). Thus N_C<=N_* with N_* independent of the clock,
h and sufficiently small ell. SGC2--3 give

    E P_G<=C_R N_* ell^(2/sigma-1).                (SGC4)

This is uniformly bounded and even tends to zero, since sigma<2.
After the positive-background finite-band convergence already proved
in PSR/PBC, SGC4 applies to the full clock. Uniform inverse-moment
claims for every finite band are unnecessary and are not asserted.

Let P_St denote the residual current of the fixed rational or full-
phase Student noise. The exact split is P_phys=P_St+P_G, hence

    E P_phys<=E P_St+C_R N_* ell^(2/sigma-1).       (SGC5)

For full-phase Student observation, RCA identifies
P_St=-partial_(J_kin A+A J_kin^T) F with the additional Gaussian
covariance held fixed. SGC5 therefore isolates that exact Student
shear current for an UPPER-bound criterion. It does not bound the
shear current itself. Its covariance-amplitude interval of length h
requires spatial noise comparable to hR to keep the matrices
comparable; an interval shrinking to zero instead leaves an inverse-
interval endpoint cost. Neither choice supplies the fixed-h fine
current bound required by FCC2.

The fixed upper-q clock used in PSG4/PSR5 does not automatically enjoy
the vanishing estimate SGC3: the rescaled cutoff then grows, and the
positive moment constant is not uniform. This note deliberately
returns to the natural-cutoff selection when paying P_G itself.
It is distinct from the bounded-remainder current payment, which
does work for a fixed cutoff with S=ell^(3/2).
