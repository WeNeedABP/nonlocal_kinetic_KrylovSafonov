# Canonical tail maps also have an unbounded full signed passive current

Date: 2026-10-27. Author: /root.
Status: complete auxiliary consequence, author checked; separate review
requested. This is a frozen-prior result. The exact Holder target remains
unresolved.

Read and reconstructed inputs:

- `canonical_tailmap_many_scale_obstruction_20261026b.md`,
  60db8d55d1130f89e1b971bfd696d85e0158b2f1 (CTM);
- `many_scale_passive_first_variation_obstruction_20261026b.md`,
  4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75 (MPF);
- `finite_prior_nonadditive_clock_profile_20261027a.md`,
  f73a9b9b7b5b3b6ed8beb73e7816122260453f3e (FNP);
- `many_scale_full_horizon_passive_obstruction_20261026b.md`,
  653720384456ed3692ba3bc63b8c25e5154eb595 (FHP);
- `full_signed_hierarchical_passive_obstruction_20261027a.md`,
  6c42c4cf3b67eec25bb20a486af03052bc43fa5e (FSH), for the order of limits.

Provenance: the finite-pair comparison and FNP's conditional-observation
jump argument were developed jointly with the viscosity worker. The
canonical extension below uses that shared lemma. Separate review is
scrutiny of the written proof, not independent discovery of its core.

## CFS1. Full signed statement, with no representation caveat

Fix `0<alpha<1`, `sigma=2alpha`, a copied stable kinetic covariance C_h,
and `0<a_0<a_1<infinity`. Use `nu(dq)=c_alpha q^(-1-alpha)dq`.
There are finite priors P_N on DISTINCT points `(y,0)`, attached colors
`0<=F_N<=1`, and one odd increasing bi-Lipschitz map T_y per spatial
state, independent of q, such that

    1/sqrt(2) <= T_y'(b) <= sqrt(3/2)  a.e.,

and the unconditional passive first variation obeys

    J_N = integral_(h>0) dh integral_(q>0) nu(dq)
                integral_(a_0)^(a_1) da/a E_copy T_pass,N(q,h,a)
                       >= c sqrt(N)-C.                       (CFS1.1)

Every fixed-N integral is absolutely convergent. Its whole positive
q/h quadrant is included before the signed value is evaluated.
There are no omitted current-size bands, copied horizons, or negative
baseline charges.

The same T_y is the CANONICAL increasing tail transport of the genuine
increment-even kernel K_y that it generates. These kernels have fixed
two-sided stable bounds independent of N. Thus neither q dependence of
the map nor freedom to choose a noncanonical Gaussian representation
explains (CFS1.1).

This disproves a structural upper bound for this full signed FROZEN
current. It supplies neither a controlled-source solution trajectory
nor a failure of the target regularity estimate.

## CFS2. A finite constant for the full latent two-scale experiment

Use MPF2's independent signs b,H, spatial locations `(b,0)`, and colors

    F=1/2+delta b+epsilon H,
    J=c_(b,H) B_q,        c_(b,H)^2=1-eta H b,
    eta=1/2.

For small fixed positive delta,epsilon the colors lie in [0,1].
This is an AUXILIARY latent experiment: the two H states at one spatial
location coincide, but their maps differ. FNP explicitly permits such
hidden-index states for its analytic lemma. All actual priors in CFS1
will have distinct locations.

The exact polynomial identity from MPF2 is

    T_lat(q,h,a)=2 epsilon delta A(C_h,q,a)
                                      +delta^2 D(C_h,q,a),    (CFS2.1)

with A strictly positive for every positive q,h,a and almost every copied
covariance. The formula uses the PRE-posterior at both observations.
No term in epsilon squared occurs, because H is hidden before observation.

Both coefficients have integrable full-quadrant budgets:

    a_* = integral dh nu(dq) da/a E_copy A(C_h,q,a)
                                                    in (0,infinity),
    d_* = integral dh nu(dq) da/a E_copy D(C_h,q,a)
                                                    in R.                (CFS2.2)

To justify integrability, apply FNP to the four latent states with
epsilon replaced by +epsilon and -epsilon, holding delta fixed. Both
color lists remain in [0,1]. Subtract their first variations and divide
by `4 epsilon delta` to obtain A. FNP's finite absolute budgets give
the absolute integrability of A. Set epsilon=0 and divide by delta^2
to obtain the absolute integrability of D; the jump maps still depend
on the hidden H and remain within the same bounds. Coincident pairs
contribute zero in FNP; cross-location pairs have half-separation one.
The strictly positive pointwise A and its measurability give a_*>0.

These constants depend only on the fixed structural parameters. They
are independent of the hierarchy length and its separation ratio.

Also let B_* be the finite full additive budget of the equal-weight
prior at (-1,0),(1,0), with colors -1,1, as in FSH4. Its first variation
is negative, with total integral -B_*. The signed value B_* includes
the square-label-difference factor four.

## CFS3. The actual canonical maps and their local limits

Keep all CTM2 definitions. Independent signs are b_1,...,b_N,H;
`delta_N=kappa/sqrt(N)`, `kappa=1/32`; L_n is MPF's stopped martingale,
with increments `delta_N A_n b_n`, and epsilon=1/8. The distinct atoms
and colors are

    Y_(N,r)=sum_(j=1)^N r^j b_j+r^(N+1)H,
    F_N=1/2+L_N+epsilon H.

For r<1/3 their locations are distinct. Define

    gamma=1+1/sigma,       beta_0=1/(1+sigma),
    d_n=r^n,              h_n=d_n^(1/gamma),
    q_n=d_n^(2/(1+sigma)), lambda_n=sqrt(q_n)=r^(n beta_0),

including lambda_0=1 and lambda_(N+1). On the adjacent annuli

    I_n=(ell_n,u_n),
    ell_n=sqrt(lambda_n lambda_(n+1)),
    u_n=sqrt(lambda_(n-1)lambda_n),          1<=n<=N,

the positive derivative of T_y is

    c_n(y)=sqrt(1-eta H A_n b_n),

and it is one elsewhere. Integrating from zero and reflecting oddly
gives precisely CTM's q-independent canonical map.

For each fixed n<=N, finite z, and fixed N,

    T_y(lambda_n z)/lambda_n -> c_n(y) z       as r->0,       (CFS3.1)

uniformly over the finitely many atoms, locally uniformly in z.
CTM3's error estimate proves this because
`ell_n/lambda_n->0` and `u_n/lambda_n->infinity`. The convergence
therefore holds at EVERY finite normalized current q=q_n k, k>0,
not just at k in [1,2]. Global upper Lipschitz control dominates the
normalized Gaussian input uniformly.

At the final hidden-color scale n=N+1, in contrast,

    ell_N/lambda_(N+1)=r^(-beta_0/2)->infinity.

The map is exactly the identity below ell_N. Consequently

    T_y(lambda_(N+1)z)/lambda_(N+1) -> z.                    (CFS3.2)

This last scale has the common additive channel. There are no further
latent digits below H.

## CFS4. No signed mass is left between hierarchy scales

Let T_(N,r) be the full actual CTM first variation and fix N. FNP gives

    E_copy integral nu(dq) da/a |T_(N,r)(q,h,a)|
      <=(C_N/h) sum_(i<j) Theta(d_ij h^(-gamma)),             (CFS4.1)

where `Theta(s)=min(s^beta,s^(-sigma))`,
`beta=min(alpha,1-alpha)>0`, and d_ij is a pair half-separation.
The probability list is uniform with M=2^(N+1) fixed. The maps have
one common Lipschitz bound, so C_N is independent of r.

Every nonzero pair distance is comparable, uniformly for small r, to
one d_n according to its first differing digit. Therefore, outside
the union of the windows

    W_n(R)=(h_n/R,R h_n),       1<=n<=N+1,

the ABSOLUTE full-q current has bound

    integral_(h outside union W_n(R)) dh
           integral nu(dq) da/a E_copy |T_(N,r)|
                                      <= C_N R^(-gamma beta).            (CFS4.2)

This follows by integrating each pair profile outside its own window,
as in FSH4a. For fixed R the windows are disjoint for all sufficiently
small r. Their number and C_N are fixed before R tends to infinity.
No uniform-in-N domination is needed or asserted in this step.

Unlike the former selected-band proof, (CFS4.2) controls every omitted
current size through FNP and controls all intermediate copied horizons
in absolute value. It therefore permits an exact FULL signed limit.

## CFS5. Exact local limits and the full signed total

Fix n and normalize h=h_n u, q=q_n k. On each compact interval
`1/R<=u<=R`, the measure transformation is

    dh nu(dq)=c_alpha du k^(-1-alpha)dk.

For each fixed positive u,k, finite Gaussian observations and copied
covariance, the spatial hierarchy isolates an earlier prefix, resolves
the nth sign at means +/-1, and collapses all later signs. The map
convergence (CFS3.1) retains the hidden H in the nth jump coefficient.
The bounded posterior expectation then has exactly MPF's local limit.

For n<=N, prefixes with A_n=1 have the latent experiment of CFS2,
with delta=delta_N and epsilon fixed. Those with A_n=0 have constant
pre-posterior and zero first variation. Future stopped-martingale
increments contribute through their conditional mean L_n, as in MPF4;
they are not incorrectly set to zero pointwise. The common offset
`1/2+L_(n-1)` cancels from the first variation.

For n=N+1 the prefix fixes L_N, the remaining visible color is epsilon H,
and (CFS3.2) gives the common additive channel. Its limiting integral
over the full normalized quadrant is -epsilon^2 B_*.

To justify ALL normalized k rather than a compact k interval, FHP1 gives
the uniform bound

    E_copy |T_(N,r)| <= C min(1,k u^(-1/alpha)).              (CFS5.1)

It is integrable against `k^(-1-alpha)dk` on each fixed compact u
interval, and is uniform in r and the finite priors. Thus dominated
convergence gives the exact local full-k limits on W_n(R).

Now let r->0 with N,R fixed. Sum the disjoint local windows and use
(CFS4.2) for their complement. Then let R->infinity. CFS2's latent
absolute integrability and BFR's additive binary bound pass the local
limits to the whole normalized quadrant. The remainder C_N R^(-gamma beta)
tends to zero for this already fixed N. This proves

    lim_(r->0) J_(N,r)
      = sum_(n=1)^N P(A_n=1)
                    [2 epsilon delta_N a_*+delta_N^2 d_*]
                                      -epsilon^2 B_*.       (CFS5.2)

All finite-r integrals are absolutely convergent by FNP. This is an
ordinary limit of finite signed integrals, not a rearrangement of an
undefined conditionally convergent expression.

MPF3 gives P(A_n=1)>=p_*>0, N delta_N=kappa sqrt(N), and
N delta_N^2=kappa^2. Hence

    lim_(r->0) J_(N,r)
       >=2 epsilon p_* a_* kappa sqrt(N)
                                      -kappa^2 |d_*|-epsilon^2 B_*.

Choose one actual sufficiently small r_N for each fixed N so that its
full signed integral is within one of this limit. This proves (CFS1.1).

## CFS6. Kernel verification and the exact remaining boundary

CTM4 applies without modification. If K_0(b)=c_sigma|b|^(-1-sigma),
then the kernel at y is the pushforward by T_y, with density

    K_y(w)=K_0(T_y^(-1)(w))/T_y'(T_y^(-1)(w))

at almost every w. Oddness gives increment evenness and the fixed
bi-Lipschitz bounds give fixed two-sided stable ellipticity. The positive
tail identity

    integral_w^infinity K_y(z)dz
       =(c_sigma/sigma)[T_y^(-1)(w)]^(-sigma)

identifies T_y as the unique increasing positive-tail transport, with
odd extension. Choose compatible bounded density versions at the finite
breakpoints. At all spatial states outside the finite prior support,
use the identity map, so the kernel is measurable everywhere.

The construction has no physical-time evolution constraint. In particular,
its exceptional spatial support may be visited for zero occupation time
by an actual kinetic law; this note makes no claim otherwise. Nor have
these bounded colors been realized as an actual classical solution with
small source, or as CSO's sharp two-fibre failure sequence.

What has been resolved is narrower and exact: the full signed frozen
passive-current bound is false even for the canonical q-independent
tail-map representation. Actual evolution, source/energy restrictions,
or a different functional are indispensable to any route that would
otherwise use that bound. The positive finite-prior FNP theorem and the
arbitrary-phase binary bound APB remain consistent with this conclusion:
their constants or number of hidden states are not uniform in N.
