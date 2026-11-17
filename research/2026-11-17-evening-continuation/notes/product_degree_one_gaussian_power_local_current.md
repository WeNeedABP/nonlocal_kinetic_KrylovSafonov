# Degree-one binary powers and a Gaussian local current with a small-p clock

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **GPC28**, version 1.
Status: exact frozen local-current lemma; independent audit requested.
The final section retains the unpriced finite-mark fourth-order term.
No full nonlocal Gaussian current, native trace estimate, or Holder
resolution is claimed.

## 1. Actual prior and Gaussian conventions

Let mu_0 and mu_1 be nonzero finite positive measures on R^n, possibly
with additional latent marks. Add the same Gaussian of actual covariance
Gamma>0 and write P_i=mu_i*g_Gamma, P=P_0+P_1. A fixed n-by-d matrix L
defines constant directional derivatives D_a=L_a dot grad and

    K=L^T Gamma^(-1)L.

At each original latent point let A be a symmetric d-by-d matrix satisfying
lambda Id<=A<=Lambda Id. The matrix may depend on the original color or
other latent information; its exact observed arrays are

    N_i=(A mu_i)*g_Gamma,  A_i=N_i/P_i,
    N=N_0+N_1,            A_*=N/P.

Thus the observed matrices remain in the same interval, and, writing
u=P_1/P, the essential common-prior relation is

    A_*=(1-u)A_0+u A_1.                                (GPC1)

Fix 0<p<=1/2. Put a=1-2p, h_p(u)=[u(1-u)]^p and

    R=P h_p(u)=P^a P_0^p P_1^p,   E=integral R.

This functional has degree one and is invariant under a common change of
observation volume. It is different from WFD28's degree-p overlap.
The first variations with respect to the two original colors are

    R_i=R[a/P+p/P_i],  i=0,1.                           (GPC2)

The physical local current, with generator A:D^2, is

    J=sum_i integral R_i sum_(a,b) D_a D_b N_i^(ab).     (GPC3)

No derivative of the measurable original matrix A is invoked.

## 2. Three Gaussian logarithms and their exact identity

Use indices j=*,0,1, with densities P_*=P, exponents a_*=a,
a_0=a_1=p, and observed matrices A_j as above. Define

    g_j=D log P_j, H_j=D^2 log P_j,
    g=sum_j a_j g_j=D log R, H=sum_j a_j H_j,
    delta_j=g_j-g,
    V=integral R sum_j a_j |delta_j|^2,
    F=integral R |g|^2.

Since a+2p=1, Gaussian posterior covariance gives

    H_j+K >= 0, H+K >= 0, F<=tr(K) E.                  (GPC4)

The last inequality is integration by parts in the constant directions:
integral R tr(H)=-F. In particular V is the exact current of E under
the common auxiliary heat generator D:D. Indeed

    sum_i integral R_i (D:D)P_i=V.                     (GPC5)

Integrating GPC3 twice by parts, and differentiating R/P_j, gives

    J=integral R {sum_j a_j delta_j^T A_j delta_j
                +sum_j a_j (Abar-A_j):H_j},
    Abar=sum_j a_j A_j.                                (GPC6)

All three arrays in this identity are built from the same original two
colors. In particular GPC1 implies

    Abar-A_*=p(A_0+A_1-2A_*)
             =p(1-2u)(A_1-A_0).                        (GPC7)

Let D_0=Lambda-lambda. Then

    ||Abar-A_*||<=p D_0,
    ||Abar-A_i||<=D_0, i=0,1.                          (GPC8)

The first of these bounds is the small-p gain. It would be unavailable
for three independently chosen coefficient labels unrelated by GPC1.

## 3. Exact lower bound

Because sum_j a_j(Abar-A_j)=0, each H_j in GPC6 may be replaced by
the positive matrix H_j+K. For a positive matrix B and a symmetric
matrix M, M:B>=-||M|| tr(B). Hence GPC4, GPC6, and GPC8 give

    J>=lambda V-p D_0 integral R
          [a tr(H_*+K)+tr(H_0+K)+tr(H_1+K)].             (GPC9)

Set W=a+2=3-2p and S=a+2/p. Integration by parts yields

    integral R [a tr(H_*+K)+tr(H_0+K)+tr(H_1+K)]
       =W tr(K)E-WF-integral R g dot
                              (a delta_*+delta_0+delta_1).

Weighted Cauchy--Schwarz gives

    |a delta_*+delta_0+delta_1|^2
                 <=S [a|delta_*|^2+p|delta_0|^2+p|delta_1|^2].

At p=1/2 the zero starred term is omitted. Combining these formulas and
Young's inequality proves the slightly sharper intermediate estimate

    J >= (lambda/2)V-p D_0 W tr(K)E
                  +[p D_0 W-p^2 D_0^2 S/(2lambda)]F.    (GPC10)

Since F<=tr(K)E and p(1-2p)<=1/8, it follows that

    J >= (lambda/2)V-p C_(lambda,Lambda) tr(K)E,
    C_(lambda,Lambda)=3D_0+17 D_0^2/(16lambda).           (GPC11)

This bound is uniform over all finite colored priors, all Gaussian
floors, all 0<p<=1/2, and all original measurable matrix fields in the
specified interval. Its Gaussian dependence is exactly tr(K). The local
positive heat reserve is lambda/2, while its risk-proportional clock is
proportional to p. When lambda=Lambda the actual identity is J=lambda V;
the displayed weaker reserve remains valid with zero clock.

## 4. Integrability and boundary justification

No latent first or second moment is needed. For a color i,

    R<=P^(1-p) P_i^p.

If M_i(y) is the actual color-i posterior expectation of a nonnegative
power of the standardized original Gaussian noise Z, Holder and Jensen
give

    integral R M_i
      <=(integral P)^(1-p)
         [integral P_i M_i^(1/p)]^p
      <=(integral P)^(1-p)
         [mu_i(1) E |G|^(r/p)]^p <infinity               (GPC12)

when M_i=E_i(|Z|^r|y). Constants here may depend on the fixed p; the final
constant in GPC11 does not. The corresponding starred posterior is paid
directly by R<=P. Posterior score and Hessian identities bound g_j,
H_j+K, and all required local current integrands by these moments.
In GPC3, P_i R_i=R[a P_i/P+p]<=R. Thus its original paired integrands
are also integrable. These estimates justify cutoffs at spatial infinity
in both integrations by parts; cutoff boundary terms tend to zero by
Cauchy--Schwarz and dominated convergence. Alternatively one may first
truncate the latent priors, prove the identities, and use the same
posterior bounds to pass to the original finite measures. Zero-mass
colors give the zero functional by a one-sided positive approximation.

## 5. Exact finite-mark consequence and its retained gap

The lemma applies to the quadratic part of an even original jump row.
It is useful to record exactly what a direct Gaussian cosh comparison
does and does not give. Fix one physical displacement h=Lw and a scalar
row lambda<=q(w)=q(-w)<=Lambda. Let

    a_h=h^T Gamma^(-1)h,
    N_i^w=(q(w)mu_i)*g_Gamma,
    L_w=sum_i integral R_i N_i^w <= Lambda E,
    J_loc,w=sum_i integral R_i partial_h^2 N_i^w.

The even mark current J_w uses the exact average of shifts by +h and -h.
The original Gaussian likelihood identity and cosh(z)>=1+z^2/2 imply

    J_w >= (exp(-a_h/2)/2) J_loc,w
           -[1-exp(-a_h/2)(1+a_h/2)] L_w.               (GPC13)

To check the coefficient, the Gaussian posterior square has integral
`J_loc,w+a_h L_w`; it is not just J_loc,w. Inserting GPC11 into GPC13
gives a positive quadratic reserve and a negative term of order
`p a_h E`, but it also leaves the nonnegative clock

    [1-exp(-a_h/2)(1+a_h/2)] Lambda E
                          =(Lambda/8)a_h^2 E+O(a_h^3 E). (GPC14)

The coefficient in GPC14 has no proved p factor. The exact physical
current vanishes at p=0, but dropping the higher cosh terms in GPC13
loses the cancellation that establishes that fact. It would therefore
be incorrect to state a full stable Gaussian current with an O(p)
leverage clock on the basis of GPC11 alone. The untouched larger marks
also remain in the actual equation. A finite-mark replacement retaining
the p gain, or a native payment of GPC14, is the next mathematical task.

## 6. Exploratory check and provenance

The reproducible random finite-prior quadrature
`experiments/product_gaussian_binary_power_current_probe.py` and its JSON
output test the optimized atomwise [1,10] scalar local current at Gaussian
variance one. Six hundred random priors gave finite worst observed
`(-J)_+/(p E)` between approximately 1.22 and 3.63 for the tested p values
0.4 down to 0.01. This is a diagnostic only and is not used in the proof.
The atoms and their coefficient assignments need not form a native
almost-binary kinetic family.

The three-logarithm representation and its use of GPC1 were derived here.
The Gaussian log-semiconvex/Fisher device is the same exact posterior
identity used for Hellinger in HSC27; the present current has degree one
and its dominant total-density coefficient cancels to order p. BPC's
degree-one binary-power current for bounded relative-score stable copies
is a separate theorem and does not supply the Gaussian extension in
GPC14. The original nonlocal target remains open.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
