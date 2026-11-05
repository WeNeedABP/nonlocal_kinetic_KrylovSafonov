# The many-scale positive obstruction uses one canonical tail map per state

Date: 2026-10-26. Authors: `/root` and
`/root/clock_hessian/general_prior_passive`.
The root proposed the annular-slope construction removing current-size
dependence; the child gives the complete construction and passage below.
Status: auxiliary strengthening proved below; independent audit requested.

Read frozen inputs:
- `many_scale_passive_first_variation_obstruction_20261026b.md`
  (MPF, 4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75).
- `many_scale_full_horizon_passive_obstruction_20261026b.md`
  (FHP, 653720384456ed3692ba3bc63b8c25e5154eb595).

The resulting map is independent of q and is precisely the monotone tail
transport of its resulting stable-comparable kernel. Therefore the example
is not an artifact of choosing different Brownian-mixture representations
for one current size or different current sizes.

## CTM1. Strengthened theorem

For every alpha in (0,1), there are finite common-velocity priors P_N,
attached colors 0<=F_N<=1, and ONE odd increasing bi-Lipschitz function
T_y:R->R for each state y, with fixed slope bounds

    1/sqrt(2)<=T_y'(b)<=sqrt(3/2)  almost everywhere,       (CTM1.1)

such that the passive endpoint at EVERY current q is

    (Y,0) -> (Y,T_Y(B_q)).                                (CTM1.2)

The maps are independent of q. For finite unions Q_N of current intervals,
the first variation defined in MPF1 satisfies

    integral_(Q_N) nu(dq) integral_0^infinity dh
           integral_(a_0)^(a_1) da/a E_copy T_N(q,h,a)
                           >=c sqrt(N)-C.                (CTM1.3)

In particular the full-q/full-h absolute and positive-part frozen-current
budgets in MPF1.3 are unbounded uniformly over these priors and kernels.
The maps T_y are the canonical increasing tail transports of the same
fixed kernels K_y that they generate. All kernels have the same ellipticity
bounds independent of N.

No assertion about the signed contribution from q outside Q_N, actual
physical-time evolution, or the target Holder estimate is added.

## CTM2. Annular slopes around the N current scales

Keep MPF3--4's signs, stopped martingale, colors, distinct locations
Y_(N,r), and scales d_n,h_n,q_n. Put

    beta=1/(1+2alpha),  lambda_n=sqrt(q_n)=r^(n beta),

and also define lambda_0=1, lambda_(N+1)=r^((N+1)beta). Let

    ell_n=sqrt(lambda_n lambda_(n+1)),
    u_n=sqrt(lambda_(n-1) lambda_n),
    I_n=(ell_n,u_n),       1<=n<=N.                       (CTM2.1)

These annuli have disjoint interiors and adjoining endpoints, since
u_(n+1)=ell_n. Their ratios satisfy, uniformly in n,

    ell_n/lambda_n=r^(beta/2)->0,
    u_n/lambda_n=r^(-beta/2)->infinity.                    (CTM2.2)

For the atom y=Y_(N,r) coded by its signs, set

    c_n(y)=sqrt(1-eta H A_n b_n),   eta=1/2,
    s_y(t)=c_n(y) if t in I_n,
    s_y(t)=1 outside union_(n=1)^N I_n,
    T_y(b)=sign(b) integral_0^(|b|) s_y(t)dt.             (CTM2.3)

At the finitely many annular endpoints define s_y arbitrarily within the
same bounds. For y outside the finite support set take T_y(b)=b. This
makes (y,b)->T_y(b) measurable. The function T_y is odd, continuous,
strictly increasing, onto R, and has precisely the uniform bi-Lipschitz
bounds (CTM1.1). It is the SAME function for all current q.

## CTM3. Each current band sees its prescribed linear slope in the limit

Fix N,n and a finite real z. For r small enough that
ell_n<lambda_n|z|<u_n, splitting the defining integral at ell_n gives

    |T_y(lambda_n z)/lambda_n-c_n(y)z|
       <=(c_+-c_-) ell_n/lambda_n,
    c_-=1/sqrt(2), c_+=sqrt(3/2).                         (CTM3.1)

If lambda_n|z|<=ell_n, the same convergence follows from the global
Lipschitz bound. Hence, uniformly over the finitely many state atoms,

    T_y(lambda_n z)/lambda_n ->c_n(y)z                    (CTM3.2)

for every finite z, and uniformly on each fixed compact z interval.
The contributions from all smaller annuli are included in the error
bound; their total radial length is at most ell_n.

At q=q_n k with k in [1,2], write B_q=lambda_n sqrt(k)G. Thus the
normalized passive displacement converges almost surely to
c_n(y)sqrt(k)G. It is dominated in absolute value by
c_+sqrt(k)|G|. On a fixed copied-horizon compact interval, the Gaussian
posterior convergence and bounded-integrand dominated-convergence argument
in MPF4 therefore apply without change. The exact limiting experiment is
still MPF2 with variance 1-eta H A_n b_n.

The centered-Gaussian total-variation estimate FHP1 remains uniform over
these nonlinear maps, since they are odd, centered on Gaussian inputs,
and have the same upper Lipschitz constant c_+. FHP2 consequently gives
uniform tails at u=0 and u=infinity. The compact-u convergence upgrades
to the entire copied-horizon integral for each selected current band.

In formulas, for each fixed N,n,

    lim_(r->0) integral_[q_n,2q_n] nu(dq) integral_0^infinity dh
                         integral da/a E_copy T_(N,r)
       =P(A_n=1)[2 epsilon delta_N a_infinity
                                      +delta_N^2 d_signed],            (CTM3.3)

with exactly FHP3's finite constants a_infinity>0 and
|d_signed|<=d_infinity. Sum the finitely many limits, choose one sufficiently
small r_N to approximate the sum within one, and use
N delta_N=kappa sqrt(N), N delta_N^2=kappa^2. This proves (CTM1.3).

## CTM4. The fixed kernel and its canonical monotone tail map

The standard subordinated Brownian jump measure in one dimension has
Levy density

    K_0(b)=c_sigma |b|^(-1-sigma),   sigma=2alpha.

Because T_y does not depend on q, its pushforward is exactly the mixture
of T_y(B_q) against the stable clock:

    (T_y)_#[K_0(b)db]
        =integral_0^infinity nu(dq) Law(T_y(B_q)).         (CTM4.1)

This equality holds first on nonnegative test functions by Tonelli and
then as an identity of Levy measures away from zero. The resulting
density, at differentiability points of the inverse, is

    K_y(w)=K_0(T_y^(-1)(w))/T_y'(T_y^(-1)(w)).             (CTM4.2)

It is even. The global bounds c_-|b|<=|T_y(b)|<=c_+|b| and
c_-<=T_y'<=c_+ give

    c_sigma c_-^(1+sigma)/c_+ |w|^(-1-sigma)
       <=K_y(w)
       <=c_sigma c_+^(1+sigma)/c_- |w|^(-1-sigma).         (CTM4.3)

At the finitely many transported breakpoints choose any density version
within these bounds, preserving evenness. The kernel is measurable in
y,w and its constants are independent of N,r. In phase variables one
may take K(x,v,v+w)=K_x(w), independent of physical time and v.

For w>0 its positive tail satisfies

    integral_w^infinity K_y(z)dz
       =integral_(T_y^(-1)(w))^infinity K_0(b)db
       =(c_sigma/sigma) [T_y^(-1)(w)]^(-sigma).            (CTM4.4)

Thus the unique increasing map that matches the positive tails of K_0
and K_y is precisely T_y. Odd reflection gives the negative side.
This verifies the claimed canonical tail-map identification, rather than
merely exhibiting an admissible but noncanonical mixture representation.

## CTM5. What remains open

The obstruction now applies even to one q-independent canonical scalar
tail map per state. It rules out prior-uniform absolute or positive-part
control of the compensated frozen first variation for the full rough
radial class. Constant-slope two-atom BFR remains valid and is consistent
with this construction: each visible split here carries a separate fine
hidden color, and the single map changes slope between well-separated
radial annuli.

The nonlinear maps outside the selected current bands no longer have to
be common additive maps. Their omitted signed contribution is not
controlled in this note. Possible cancellation across ALL current sizes,
actual-time source/energy constraints, and the full Holder target remain
unresolved. The construction has not produced a classical bounded-source
solution realizing these priors for a uniform time interval.
