# A deterministic scaled Gaussian reduces the remaining copy to one Fisher comparison

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **DGI37**.
Status: exact observer geometry and CONDITIONAL complete-current criterion.
The nonlinear joint-energy/Fisher comparison stated below is NOT proved.

## 1. Purpose and exact inherited interfaces

UPF37 (`5bd98ebc68f0fb89132bb2345ee0df2d3282945c`) gives a native
fine floor for the unweighted PNS sum

    P=K mu, a_i=K(u_i^k mu), N=int P^(1-p)sum_i a_i^p,
    k=c/p, c>=2 fixed, U_c=int sum_i u_i^c dmu, Z=N-U_c.

Its source/baseline ledger costs O(c/H), and its endpoint argument uses
only a scaled positive Gaussian and appropriate normalized covariance
bounds. IPG37 proves a separate Cp frozen leading clock. Neither result
allocates the complete live receiving current and covariance derivative.

PJB37 (`9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`) and its audit
`8065e3180dd401802d07fc6f751b1baa73341a6e` identify a joint Bregman and
hidden-noise variance mechanism in a quadratic model. GFI37
(`90be61ed523293f77c9160b2cc309fceff1642d9`) supplies a genuine Gaussian
fiber interpolation, with audit `d47818ca668331749dc24d0caf5079b2f9656bc1`.
These do not yet give the required nonlinear weighted comparison.

The following observer removes random normalized-cap bookkeeping if that
core nonlinear comparison can be established directly for Gaussian Fisher.
It is an alternative to the literal capped RTO observer, not a claim that
its local Fisher equals a finite covariance copy already studied elsewhere.

## 2. Exact kinetic covariance and directional inverse scale

Write sigma=2 beta in (0,2), n=2/sigma, tau=T-t, and in fixed terminal
free coordinates use L_s=((T-s)I,I)^T. For a fixed A>0 set

    Gamma_(p,A)(t)=p A int_t^T (T-s)^(n-1)L_s L_s^T ds.

Direct integration gives

    Gamma_(p,A)(t)=p A D_tau G_sigma D_tau,
    D_tau=diag(tau^(1+1/sigma)I,tau^(1/sigma)I),
    G_sigma=[[1/(n+2),1/(n+1)],
             [1/(n+1),1/n]] tensor I.

The determinant of the scalar two-by-two block is
1/[n(n+2)(n+1)^2]>0. Thus the full phase covariance is positive at
every positive age. Its exact calendar derivative is

    Gamma'_(p,A)(t)=-p A tau^(n-1)L_t L_t^T.                 (D1)

For the actual physical velocity mark,

    L_t^T Gamma_(p,A)^(-1)L_t
       =[2(n+1)/(p A tau^n)]I,
    kappa^2=K_sigma/(p A tau^(2/sigma)),
    K_sigma=2+4/sigma.                                    (D2)

Indeed (1,1)G_sigma^(-1)(1,1)^T=2(n+1). The directional physical
metric is isotropic even though the phase covariance has kinetic cross
terms. No velocity-only Gaussian replaces the full phase observation.

## 3. The actual deterministic covariance term

For the unweighted sum define its exact directional entropy Fisher by

    V_L=p(1-p)sum_i int P^(1-p)a_i^p
                   |L_t^T grad log(a_i/P)|^2.

The Gaussian heat identity for the concave homogeneous power gives
the covariance contribution

    -(p A/2)tau^(2/sigma-1) V_L.                           (D3)

This is the derivative of the optimized value, with the old-output Euler
stationarity included. It is one local Fisher term, not an additional
term to add to a separately counted whole Poisson copy. The observer in
this note has no Poisson variance marks.

An actual intrinsic posterior floor has the analogous exact Fisher with
its effective slot a_i+eP and the same linear-mass subtraction. A fixed
terminal-chart covariance floor adds no derivative. Such variants must
keep their own source/baseline and endpoint conditions.

## 4. A precise sufficient nonlinear premise

Suppose, on the SAME actual unweighted source-feasible law, its complete
material and physical N current, after separating the paid scalar source,
satisfies

    J_complete >= C_res p^beta kappa^(sigma-2) V_L
                         -C_err p kappa^sigma,             (D4)

where C_res>0 and C_err are independent of p,H, the native classical
stage, and the covariance scale A. They may depend on fixed c and the
structural tuple. All receiving means, true caps, source-dependent rows,
and full stable tails belong to J_complete. D4 is the OPEN premise.

Substitution of D2 gives the exact reserve coefficient

    C_res p^beta kappa^(sigma-2)
      =C_res K_sigma^((sigma-2)/2)
                         p A^(1-beta)tau^(2/sigma-1).

Choose A once so that

    A^beta <= C_res K_sigma^((sigma-2)/2).                  (D5)

Then D4 pays twice D3's coefficient, leaving a positive margin. The
remaining adverse calendar coefficient is

    C_err K_sigma^beta A^(-beta) p^(1-beta)/tau.            (D6)

The fixed-power baseline and scalar source remain O(c/H). Since A,c are
fixed before H,p, the latter factor tends to zero with p.

## 5. Native faces and parameter order

The normalized covariance Gamma_(p,A)/p is the fixed positive kinetic
Gramian A D_tau G_sigma D_tau. At the saturated two-atom entrance,
UPF/IPC's exact Gaussian affinity yields a positive coarse gap z_*(A),
uniform for sufficiently small p. It can be very small as A decreases,
but A is fixed before the choice of H.

UPF's own-noise rescaling eta=sqrt(p)xi and good/bad opposite-base split
apply to this deterministic normalized Gramian. Its covariance moments
are simply fixed constants. Thus, for p log H<=1,

    Z(T-tau)<=B(c,theta)/H+C(A,c,theta)exp(c theta)
                                      tau^(c c_phi m_0/(sigma H)).

Choose H so that the O(c/H) source and endpoint floors are small relative
to z_*(A), then choose a positive fine age with logarithm O(H log H).
Choose p afterwards so that D6 integrated up to that age is small. A
strict contradiction would follow from D4. The classical native stage
is chosen last to preserve the saturated entrance and every fixed
parameter. This is a conditional argument, not a completed proof.

Unlike the random observer, this deterministic covariance already has a
strict uniform positive lower eigenvalue on the closed positive-age band
0<=t<=T-tau_f. Thus no extra covariance floor is needed merely to construct
the fixed-stage actual law. IPJ's positive feature-mass band and Gaussian
ratio argument apply with that deterministic lower eigenvalue. If the
raw selector is optimized, it must belong to this precise unweighted
objective; the bounded global base test uses the tight-tail continuity
argument recorded in corrected RFL, and the colored receiving products
remain supported in the finite stage's active cap set.

An optional fixed terminal-chart floor can also be retained. To preserve
the fine face it must be at most a constant times
p A tau_f^(2(1+sigma)/sigma). A version of D4 for that actual covariance
is then required. Its inverse physical metric decreases, so the factor
kappa^(sigma-2) increases; this direction must not be reversed. The exact
equality D2 is only for zero floor.

For an intrinsic posterior floor exp(-L0/p), endpoint errors exp(-L0)
remain. If a putative C_res depends on L0, the order of A,L0,H must be
checked explicitly: one cannot choose A from L0, then choose H from
z_*(A), and silently assume the earlier exp(-L0) error is below 1/H.
The unfloored statement of D4 avoids that particular circular choice;
its finite-stage integrability and law construction remain necessary.

## 6. What this reduction does not prove

PJB's quadratic balance explains the scale p^beta: baseline curvature
contributes p, while hidden Gaussian variance contributes the normalized
frequency. Their sum controls a local Fisher term at the critical
frequency of order p. GFI proves a corresponding linear Gaussian
interpolation for arbitrary functions on a noise fiber.

The nonlinear power Bregman carries genuine Euler-dependent weights.
An intrinsic floor bounds those weights only by exp(O(L0/p)), so an
unweighted Gaussian fiber inequality cannot simply be transferred through
a bounded-density comparison. That weighted nonlinear step, as well as
the rough-row allocation in D4, remains open. The deterministic observer
only makes the remaining analytic statement and its required constants
more direct; it does not supply them.
