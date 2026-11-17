# Finite mark complexity of an observed Gaussian generator

Date: 17 November 2026 UTC. Author: /root.
Identifier: **OGQ28**, version 2.
Status: written auxiliary approximation theorem; independent audit requested.
The exact target remains unresolved. The actual physical law is unchanged.

This tests whether the infinite family of mark-dependent row labels can be
approximated after observation without a regularity assumption on the row.
A logarithmic radial partition works uniformly over a declared finite
positive-floor Gaussian family. Its complexity is linear in the logarithmic
width range at fixed tolerance, rather than exponential in that range.
This is an observed-generator estimate, not approximation of the classical
equation or a new uniform Hilbert factorization of the original kernel.

## 1. Exact setting and statement

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let mu be a finite positive measure
on latent states zeta, with physical coordinate Z(zeta) in R^n. History may
be included in zeta. Suppose the original multiplier is measurable and

    lambda <= q(zeta,w)=q(zeta,-w) <= Lambda.

For an actual centered Gaussian density p_C with positive covariance C,
and a deterministic linear map L:R^d -> R^n, put

    J_(L,w)phi(y)=[phi(y+Lw)+phi(y-Lw)-2phi(y)]/2,
    kappa=||C^(-1/2)L||_op.

The observed physical source is the L1 function

    A_(C,L)^q mu(y)
       =int mu(dzeta) int q(zeta,w)
                           J_(L,w)p_C(y-Z(zeta)) nu(dw).       (OGQ1)

The paired definition preserves the original principal-value convention.
At kappa>0 its absolute L1 norm is at most C Lambda mass(mu) kappa^sigma.

Fix 0<kappa_0<=kappa_1<infinity, 0<epsilon<=1/8, and 0<tau<=1/8.
There is one finite symmetric partition, selected BEFORE C,L and mu,
and a row q_hat depending on q through its exact cell averages, such that

    lambda<=q_hat(zeta,w)=q_hat(zeta,-w)<=Lambda,
    R_H(q_hat)<=Lambda sqrt(N+1),                           (OGQ2)

and, simultaneously for all kappa in [kappa_0,kappa_1],

    ||A_(C,L)^q mu - A_(C,L)^q_hat mu||_1
       <=C Lambda mass(mu) kappa^sigma [tau+rho_sigma(epsilon)], (OGQ3)

where

    rho_sigma(epsilon)=epsilon,                    sigma>1,
                      =epsilon log(e/epsilon),     sigma=1,
                      =epsilon^sigma,              sigma<1,   (OGQ4)

and

    N<=C_(d,sigma) epsilon^(-d)
           [1+log(kappa_1/kappa_0)+log(1/tau)].               (OGQ5)

Constants may depend on d,sigma, but not on base regularity, the row,
the measure, the Gaussian anisotropy, or the location of its prior.

The same partition works for a declared family of physical times and
Gaussian parameters whenever the displayed kappa interval contains all
members. The cell labels then depend on the physical time/history but
NOT on the observation parameter after declaration. This last point
avoids an unrecorded moving-label derivative.

## 2. Gaussian translation estimates

After whitening by C, the directional second Gaussian difference gives

    ||J_(L,w)p_C||_1 <=C min(kappa^2 |w|^2,1).               (OGQ6)

For two marks w,a, differentiation of the paired translation gives both

    ||J_(L,w)p_C-J_(L,a)p_C||_1
       <=C kappa |w-a|,

and, using cancellation of the first derivative at mark zero,

    ||J_(L,w)p_C-J_(L,a)p_C||_1
       <=C kappa^2 (|w|+|a|)|w-a|.                         (OGQ7)

A third bound is a structural constant. To prove the second line,
integrate the mark derivative along the segment from a to w and write
the difference of the two translated Gaussian gradients as an integral
of its Hessian. Its L1 norm is bounded by C times the whitened mark
length. These bounds use only one-dimensional directional derivatives
of a standard Gaussian and are uniform in its anisotropy.

Thus if min(|w-a|,|w+a|)<=epsilon |w|, evenness of J implies

    ||J_(L,w)p_C-J_(L,a)p_C||_1
       <=C min(epsilon (kappa|w|)^2,
                epsilon kappa|w|,1).                        (OGQ8)

The integral of this bound against nu is

    C kappa^sigma int_0^infinity
          min(epsilon u^2,epsilon u,1) u^(-1-sigma)du
       <=C kappa^sigma rho_sigma(epsilon).                 (OGQ9)

Split at u=1 and u=1/epsilon. The first piece is
epsilon/(2-sigma). The middle is epsilon times
int_1^(1/epsilon) u^(-sigma)du, and the last is epsilon^sigma/sigma.
These are exactly the three cases in OGQ4. No row continuity in w is used.

## 3. One fixed partition and the exact cancellation within each cell

Choose

    r=tau^(1/(2-sigma))/kappa_1,
    R=tau^(-1/sigma)/kappa_0.                               (OGQ10)

Partition r<=|w|<=R into radial shells with ratio 1+c epsilon
and angular cells of diameter at most c epsilon on the projective
sphere (opposite directions identified). The inverse image of each
cell is centrally symmetric. Choose a representative a_j so that
every w in cell E_j has min(|w-a_j|,|w+a_j|)<=epsilon |w|.
Use a smaller structural c if necessary. Such Borel partitions can
be chosen with at most C epsilon^(-d) [1+log(R/r)] cells, which
is OGQ5. For d=1 the angular count is one.

Every E_j has finite positive nu mass. Define

    q_j(zeta)=nu(E_j)^(-1) int_(E_j) q(zeta,w)nu(dw),
    q_hat(zeta,w)=q_j(zeta) on E_j,
                 =lambda for |w|<r or |w|>R.               (OGQ11)

These exact averages are measurable and remain in [lambda,Lambda].
For each latent sender separately,

    int_(E_j) [q(zeta,w)-q_j(zeta)]nu(dw)=0.

Consequently the cell's error is EXACTLY

    int_(E_j) [q(zeta,w)-q_j(zeta)]
           [J_(L,w)p_C-J_(L,a_j)p_C](y-Z(zeta))nu(dw).     (OGQ12)

This is why the coefficient itself need not be approximately constant.
The representative is subtracted inside the integral; its generator
is not substituted as a new atomic physical jump law.

Integrating the absolute L1 norm, using |q-q_j|<=2Lambda,
and applying OGQ9 gives the middle-mark part of OGQ3. On the omitted
small ball and large tail, OGQ6 gives respectively

    C Lambda mass(mu) kappa^2 r^(2-sigma),
    C Lambda mass(mu) R^(-sigma).

By OGQ10 these are each bounded by
C Lambda mass(mu) tau kappa^sigma throughout the whole declared
kappa interval. This proves OGQ3, including every receiving tail.

For the factor bound, let E_0 be the complement of the cells and
write q_hat=<b,c>, with b=(lambda,q_1,...,q_N) and
c=(1_(E_0),1_(E_1),...,1_(E_N)).
Then ||b||<=Lambda sqrt(N+1), ||c||=1 and c is even.
This proves OGQ2. It does not factorize q itself.

## 4. Exact same-law time-integrated source

Let mu_t be an actual finite colored or uncolored occupation marginal,
and q_t its actual full row. Apply OGQ11 at every physical time using
the SAME declared cells. The physical law remains q_t. Algebraically,
its Gaussian observed equation can be written as the q_hat_t equation
plus the literal signed source E_t=A^q mu_t-A^q_hat mu_t. Its bound is

    int ||E_t||_1 dt
       <=C Lambda [tau+rho_sigma(epsilon)]
                    int mass(mu_t) kappa_t^sigma dt.        (OGQ13)

This is valid for each nonnegative original-color submeasure separately.
If original histories are retained, average only after the pointwise
cell cancellation. No state-Markov projection is required.

For the SGC kinetic backward Gaussian family at fixed structural
amplitude, on s in [0,T-r_f],

    int kappa_(s,T)^sigma ds=C log(T/r_f).                  (OGQ14)

A predeclared bounded terminal strip, an observation floor r_f=exp(-sigma z),
and a fixed positive coarse covariance therefore give

    integrated L1 source <=C [tau+rho_sigma(epsilon)](1+z),
    N<=C epsilon^(-d)[1+z+log(1/tau)].                     (OGQ15)

The labels are fixed across the WHOLE smoothing family used in an argument.
Selecting fresh cells at each age/width would be a different construction
and would need its own moving-label terms.

## 5. A precise parameter consequence and what it does not prove

Set a_sigma=min(1,sigma). For a declared maximal log width Z>=2,
choose epsilon=Z^(-r0), with r0>1/a_sigma, and tau=rho_sigma(epsilon).
Then the total source in OGQ15 tends to zero:

    C Z^(1-r0 a_sigma)                              sigma!=1,
    C Z^(1-r0) log Z                                sigma=1.

Meanwhile N is at most C Z^(1+r0 d), with only structural/logarithmic
changes at sigma=1. Thus the required observed-generator rank is polynomial
in log width, despite the exponentially small actual observation floor.

There is a useful endpoint-only calibration. Suppose an independently
proved k-copy functional has fine boundary bounded by C_k B_z^(k/2),
where B_z<=C/z is the SAME original-prior risk and k is fixed. For a partition declared at maximal width Z, the actual mixed bound is

    N^m B_z^(k/2) <= C_k Z^[m(1+r0 d)] z^(-k/2).

At endpoints with z>=c Z for a fixed c>0 (in particular z=Z), this
prefactor is paid algebraically by taking

    k/2 > m(1+r0 d).

This condition is NOT asserted uniformly over a broad interval
[Z_min,Z_max] with Z_min/Z_max tending to zero and a single partition
chosen using Z_max. On such an interval retain the displayed mixed
power, or choose k using its actual relation between Z_min and Z_max.
No alteration of the declared cells after selection is made.

At a fixed positive coarse Gaussian covariance, a fixed finite number
of genuine conditional original-color copies still has a positive coarse
affinity, provided the original color masses and compact core are structural.
This observation changes a parameter test; it does NOT produce the needed
current. Neither an L1 source estimate nor an endpoint estimate alone
controls a sublinear affinity's unbounded color gradients.

In particular:

- OGQ13 is NOT a bounded classical-equation residual:
  no uniform derivative norm of W_j is available.
- The actual row is still q; applying PEA/HFA to it as if q=q_hat would
  discard E_t. Their constants and exponents depend on the factor norm.
- The unweighted L1 residual cannot simply be paired with an unbounded
  Hellinger/sublinear posterior score or an arbitrary rare-color denominator.
- A binary tensor current needs its exact source weights, coefficient
  labels, all observation directions, fine/coarse faces and physical clocks.
  Tensorization is not inferred to cancel any of them.
- Sending the observation floor to zero at a fixed structural factor bound
  is not justified: N still diverges. Generic phase Lp regularity is not claimed.

The next executable test is an actual weighted signed-current bound for
the OGQ12 residual, before it is estimated in absolute L1, combined with
the same original-color tensor family. A failure should identify which
receiver/posterior term defeats the proposed gain.

## Dependencies and provenance

The proof of OGQ1--15 is elementary and written above. PEA
(root_factorized_power_occupation.md, blob
6b070a27abe74cc07f319026ce1036ddfd7f0b54) and HFA are cited only to
explain the additional factor parameter and the unresolved use-point.
SGC27 supplies the exact covariance convention used in OGQ14.
SFF27 supplies B_z<=C/z where that endpoint premise is invoked.
No new Hölder, occupation-density, or common-flow theorem is asserted.

Version 1, Git blob 10efb53756543cb275aa92a97fcbdc3d72ba689a, is preserved
at ../versions/root_observed_generator_logarithmic_mark_partition_v1.md.
Version 2 repairs the endpoint calibration identified independently by
/root/product_current: the maximal declared width Z and selected width z
must not be silently identified. The generator theorem OGQ1--15 is unchanged.
