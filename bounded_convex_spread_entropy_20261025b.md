# Bounded convex spread entropy with singular collision dissipation

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate review requested.
The signed physical transport contribution remains unproved. This note does
not assert the requested Holder estimate.

The construction integrates the already proved many-copy inverse powers over
their regularization scale. It retains convexity, makes entropy endpoints
uniformly bounded, and retains a singular small-spread collision source. No
density-dependent velocity radius or optimized core center is used.

## BCS1. Definition and bounded convexity

Fix d>=1, 0<sigma<2 and the stable bounds lambda,Lambda. Choose beta in
(0,1), and an integer N for which MFS1.1 in
`many_copy_fractional_spread_20261025.md` holds. Fix 0<kappa<sigma. Write

    R(V_1,...,V_N)^2=sum_i |V_i-Vbar|^2,
    H_e(R)=integral_e^1 z^(beta+kappa-1)(z^2+R^2)^(-beta/2) dz,
    G_e(R)=integral_e^1 z^(beta+kappa-1)
                              (z^2+R^2)^(-(beta+sigma)/2) dz,

where 0<e<1. For a finite positive velocity measure f, set m=int f and
pi=f/m when m>0, and define

    Phi_e(f)=m E_(pi^N) H_e(R),
    D_e(f)=m E_(pi^N) G_e(R).

Both functionals are defined to be zero at the zero measure. Then

    0<=Phi_e(f)<=m/kappa,                         (BCS1.1)

uniformly in e. Phi_e is convex and degree-one homogeneous. Indeed it is a
positive integral of the convex q=1 functionals CIE1.1, and the bound follows
from (z^2+R^2)^(-beta/2)<=z^(-beta). As e decreases to zero, monotone
convergence defines Phi_0 with the same bound and convexity. D_e and D_0
are also convex, by the same positive Gaussian representation with exponent
beta+sigma; no generator statement for that larger exponent is needed.

For clarity, the Gaussian identity underlying this assertion is

    exp(-t R^2)=(Nt/pi)^(d/2) integral_b
                                     product_i exp(-t|V_i-b|^2) db.

The Laplace integral for a negative power expresses every displayed
functional as a positive mixture of

    F(m,Q)=m^(1-N)Q^N,
    Q=int exp(-t|v-b|^2)df(v).

F is the ordinary convex perspective of Q^N. This gives a direct proof
independent of any smooth density in velocity.

## BCS2. Exact singularity retained by bounded entropy

Let H_0,G_0 denote the integrals starting at zero. For 0<R<=1,

    c R^(kappa-sigma)<=G_0(R)<=C R^(kappa-sigma).  (BCS2.1)

To check this, substitute z=Ru. The remaining integral is

    integral_0^(1/R) u^(beta+kappa-1)
                                  (1+u^2)^(-(beta+sigma)/2) du.

It is bounded above uniformly because beta+kappa>0 at zero and kappa<sigma
at infinity, and bounded below by its integral over (0,1). For R>=1,
G_0(R) is comparable to R^(-beta-sigma). At R=0 it is infinite.

The entropy itself has finite maximum H_0(0)=1/kappa. Moreover

    H_0(0)-H_0(R) is comparable to R^kappa, 0<R<=1. (BCS2.2)

Here the substituted integrand is
u^(beta+kappa-1)[u^(-beta)-(1+u^2)^(-beta/2)]. It is positive; at infinity
it is O(u^(kappa-3)), and at zero it is O(u^(kappa-1)). The condition
kappa<sigma<2 supplies both integrability requirements. The bounded kernel
is therefore allowed a nonquadratic cusp at zero. All actual weak-generator
arguments below first use e>0, where H_e is smooth.

## BCS3. Actual collision and killing calculation

At a fixed spatial point, let each sampled velocity have an increment-even
jump kernel between lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma). These
may depend arbitrarily on the source velocity and on the common spatial
point. Collisions preserve m. Applying MFS1.1 at every z in the positive
mixture gives

    (partial_t Phi_e)_collision <= -c lambda N D_e. (BCS3.1)

The constant is independent of e and of the velocity posterior. For fixed e,
bounded-test differentiation and Fubini justify this identity; each inverse
power is smooth and has a bounded generator depending on e. The sampled
copies express a polynomial functional, and no false conditional independence
of actual evolved coefficients is being introduced.

The same useful estimate holds, up to C m, when jumps larger than one are
removed and their original bounded killing rate is retained:

    (partial_t Phi_e)_(retained collision+killing)
                              <=-c lambda N D_e+C m. (BCS3.2)

Here is the uniform tail argument. The removed-coordinate jump operator
acting on H_e has absolute value at most C_N/kappa, because 0<=H_e<=1/kappa
and the stable rate on |w|>1 is finite. Thus removing those jumps changes
the N-copy collision term by at most C m. If killing has rate q(v)<=Q_*,
the N-fold numerator B=m^N E H_e decreases under killing, while
Phi_e=m^(1-N)B. The increase from differentiating m^(1-N) is at most
(N-1)Q_*Phi_e<=C m. This proves BCS3.2. No physical-boundary killing term
is omitted; the assertion is only for the bounded large-jump killing law
used in APC1.

Positive spatial convolution preserves the source-conditioned even stable
kernel and bounded killing rate as in NDP1, so the calculation applies
pointwise to the actual spatially smoothed law.

## BCS4. Collision plus the actual pressure budget forces a density power

Now work in d=1 with APC1's killed bounded-jump law, spatial convolution,
and posterior variance S. Let p=(sigma-kappa)/2>0 and

    q=1+p/(p+1)=1+(sigma-kappa)/(sigma-kappa+2).       (BCS4.1)

This q belongs to (1,2). Since E_(pi^N)R^2=(N-1)S and the function
u -> G_0(sqrt(u)) is convex and decreasing, Jensen gives

    D_0(f)>=m G_0(sqrt((N-1)S)).                    (BCS4.2)

Consequently, for a structural C,

    m^q<=C[D_0(f)+m^2 S+m].                        (BCS4.3)

Proof: m<1 is covered by m. For m>=1 and S>=1/(N-1), the term m^2S
covers m^q up to a structural constant. In the remaining region BCS2.1
gives D_0>=c m S^(-p). If S=0 the right side is infinite. For S>0 put
y=m^(1/(p+1))S. Then

    m S^(-p)+m^2 S=m^q[y^(-p)+y]>=c_p m^q,

proving the claim.

APC1 proves int_0^T int(m+m^2)S dxdt<=C(T,R_0), uniformly in the spatial
convolution scale. It does not bound D_0 automatically. If the signed
time-integrated physical transport of Phi_e is uniformly bounded above,
then BCS1.1, BCS3.2 and the pressure budget give

    integral_0^T integral m^q dxdt<=C.              (BCS4.4)

Indeed integrate BCS3.2 plus the exact transport term first at fixed e,
use both bounded entropy endpoints, then send e down to zero by monotone
convergence in D_e, and use BCS4.3. The implication is conditional on that
signed transport bound. It must be uniform jointly in e and the spatial
convolution scale. For the PO transfer it must additionally be uniform over
the normalized bounded-velocity starting points, initial time offsets and
horizons T<=1 specified in APC4. The one-dimensional PO/Hölder transfer, including
large-jump renewal, would then follow exactly as in APC4.

## BCS5. A uniform transport-dual bound from the same positive mixture

For smooth spatial laws with finite second velocity moment and justified
spatial flux removal, let F_e be the nonnegative Fisher integrand obtained
by integrating U_x^T D^2F(U) U_x over the Gaussian mixture defining Phi_e,
where U=(m,Q). For ordinary Gaussian spatial convolution with variance a,

    partial_a integral Phi_e dx=-(1/2) integral F_e dx. (BCS5.1)

The physical transport contribution has the exact form

    T_e=integral_x integral_mixture U_x^T D^2F(U) J,
    J=(j,J_Q), j=int v df, J_Q=int v exp(-t|v-b_0|^2)df. (BCS5.2)

Here b_0 is the fixed Gaussian feature center. Since F has degree one,
D^2F(U)U=0, so one may subtract the actual local mean b=j/m from J
pointwise. No derivative of b is created by this pointwise Hessian identity.

Let p_g=Q/m and b_g=J_Q/Q when Q>0. The exact quadratic cost is

    J^T D^2F(U)J=N(N-1)m p_g^N |b_g-b|^2.           (BCS5.3)

For d>1 sum the same formula over spatial coordinate components. Weighted
Cauchy--Schwarz gives

    p_g^N |b_g-b|^2
       <=p_g^(N-1) E_pi[|V-b|^2 exp(-t|V-b_0|^2)].

Integrating the Gaussian mixture at fixed regularization z identifies
the right side with

    E_(pi^N)[|V_1-b|^2(z^2+R^2)^(-beta/2)]
       <=z^(-beta) S.

The further z integral therefore proves the uniform estimate

    integral_mixture J^T D^2F(U)J<=N(N-1)mS/kappa.   (BCS5.4)

In particular, for every positive scalar function eta(x), ordinary matrix
Young gives

    |T_e|<= (1/2) integral eta F_e dx
       +[N(N-1)/(2kappa)] integral eta^(-1)mS dx.   (BCS5.5)

Choosing eta=(1+m)^(-1) makes the second term exactly an APC-paid pressure
quantity. What remains is the weighted Fisher term

    integral_0^T integral F_e/(1+m) dxdt.            (BCS5.6)

No bound for BCS5.6 is proved here. In particular BCS5.1 is a derivative in
an auxiliary smoothing parameter, not physical time. Its bounded entropy
endpoint controls its integral in that parameter, and cannot be relabeled
as a physical-time bound or a zero-smoothing trace estimate.

The formal nonlinear spatial diffusion Hf=partial_x((1+m)^(-1)f_x)
would dissipate precisely BCS5.6. It does not commute with physical
transport Tf=-v f_x: their Frechet commutator is

    H'(f)Tf-T Hf
      =partial_x[(1+m)^(-2)(j_x-vm_x)f_x].           (BCS5.7)

Its total velocity mass is zero, but its entropy contribution has no
established sign or bound. The root's separate nonlinear-heat countercheck
tests this material defect. It is not permissible to drop it.

## Scope and next obligation

BCS1--5 give a bounded convex posterior entropy, a uniform small-spread
collision source, the exact density coercivity exponent, and a pressure-paid
dual transport term. The remaining burden is one explicit signed transport
integral, or the stronger physical-time weighted Fisher bound BCS5.6. The
mixture removes an endpoint difficulty of CIE without claiming to remove
the transport difficulty. The full target remains unresolved.
