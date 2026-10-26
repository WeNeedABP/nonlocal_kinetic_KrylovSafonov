# Two exact limits on holding or repeatedly recapturing one affine phase

Date: 2026-10-26. Authors: `/root/quantitative_coupling` (proposal),
`/root/quantitative_coupling/phase_renewal_check` (independent reconstruction).
Status: complete auxiliary calculation, reconstructed and self-checked;
separate parent review pending. No target counterexample is asserted.

This tests a specific continuation of BC25: after a first affine-phase
meeting, keep that SAME phase much smaller than its natural noise scale
through a nonzero deterministic window. It applies to two different
constant marginal kernels. It does not assert that these two laws are
two starts of one globally constant target kernel.

Complete source read: `backward_coupling_20261025.md`. The forced
difference-tail argument KP15 of `coupling_probe.md`, source blob
`db4951cee5f2ffa7472a29b1d9e44834702d4ba1`, is reconstructed below rather
than used as an unstated coupling theorem.

## PRM1. A deterministic-time discrepancy for every coupling

Fix `0<sigma<2` and `0<lambda<Lambda`. Let the two scalar velocity laws
have constant symmetric Levy densities

    lambda |w|^(-1-sigma) dw,    Lambda |w|^(-1-sigma) dw.

Their starts `(x_i,v_i)` are deterministic. The joint coupling of their
whole paths may be arbitrary; it need not be coadapted. Write

    kappa_sigma = integral_R (1-cos w)|w|^(-1-sigma)dw > 0,
    Y_i(t)=X_i(t)+(T-t)V_i(t),
    A_t=integral_0^t (T-r)^sigma dr,   0<t<=T.

Each marginal has the exact representation

    Y_i(t)=x_i+T v_i+integral_0^t (T-r)dL_i(r).

Therefore its characteristic-function modulus is

    |E exp(i xi Y_i(t))|
       =exp(-a_i kappa_sigma A_t |xi|^sigma),
    a_0=lambda, a_1=Lambda.

Set `r_t=(kappa_sigma A_t)^(1/sigma)` and
`Delta=exp(-lambda)-exp(-Lambda)>0`. The reverse triangle inequality
and `|exp(iu)-exp(iv)|<=2 min(1,|u-v|)` give, at `xi=1/r_t`,

    E min(1,|Y_1(t)-Y_0(t)|/r_t) >= Delta/2.       (PRM1.1)

Initial phase offsets change only characteristic arguments, so the
lower bound is uniform in those offsets. For every `0<p<=1` it also
implies

    E min(1,(|Y_1(t)-Y_0(t)|/r_t)^p) >= Delta/2.

In particular, for `0<epsilon<Delta/2`,

    P(|Y_1(t)-Y_0(t)|>epsilon r_t)
                                        >=Delta/2-epsilon. (PRM1.2)

Indeed the truncated first power is at most epsilon on the complementary
event and at most one everywhere. This excludes convergence to zero in
probability after division by the natural phase scale, at a deterministic
time, for this pair of marginal laws. Any sequence of recapture rules
that preserves these marginals is subject to the same bound.

The statement is compatible with a high-probability FIRST phase meeting
at a random time. It says nothing about the law at that stopping time,
nor about choosing a different phase at later stages.

## PRM2. An exponential tube-survival bound for every coadapted coupling

Now assume a causal joint semimartingale coupling with joint predictable
Levy kernel Pi_t(dw_0,dw_1), allowing one coordinate to be zero, whose
marginals are the two constant measures above. No independent residual
component or Markov dependence on the difference is assumed.

Let N_t be its nonzero velocity-difference jump measure. For rho>0 and
R>rho, every pair with `|w_1|>R` and `|w_1-w_0|<=rho` has
`|w_0|>R-rho`. Thus, pointwise in the predictable past,

    N_t(|z|>rho) >= (2/sigma)
                     [Lambda R^(-sigma)-lambda(R-rho)^(-sigma)].

All sets counted are bounded away from zero. Optimize at
`q=(lambda/Lambda)^(1/(1+sigma))`, `R=rho/(1-q)`, to obtain

    N_t(|z|>rho) >= c_* rho^(-sigma),
    c_*=(2/sigma)
        (Lambda^(1/(1+sigma))-lambda^(1/(1+sigma)))^(1+sigma)>0.
                                                        (PRM2.1)

For the affine phase difference D=Y_1-Y_0, its jump at t is
`Delta D_t=(T-t)(Delta V_1-Delta V_0)`. Fix a deterministic window
`[u,v]` with `0<=u<v<=T`, and a width eta>0. The counting process of
phase jumps larger than `2 eta` has predictable rate k_t satisfying

    k_t >= c_* (2 eta)^(-sigma)(T-t)^sigma=:b_t.

This rate is locally integrable and bounded above on the window by a
structural multiple of `eta^(-sigma)(T-t)^sigma`: a difference exceeding
`2 eta/(T-t)` requires at least one marginal increment exceeding
`eta/(T-t)`. Thus the first-event compensation argument is legitimate.

Let H_t indicate that no such jump occurred in `(u,t]`. Compensation
of its first jump gives

    E[H_t | F_u]
      =1-E[integral_u^t H_(r-) k_r dr | F_u].

Hence its absolutely continuous survival function has derivative at
most `-b_t E[H_t|F_u]` almost everywhere. Gronwall yields

    P(no phase jump larger than 2 eta in (u,v] | F_u)
       <=exp[-c_* (2 eta)^(-sigma)
                              integral_u^v (T-r)^sigma dr].

If `|D_t|<=eta` for EVERY t in `[u,v]`, including left limits and jump
endpoints, no phase jump can exceed `2 eta`. Consequently

    P(sup_(u<=t<=v)|D_t|<=eta | F_u)
       <=exp[-c_* (2 eta)^(-sigma)
                              integral_u^v (T-r)^sigma dr]. (PRM2.2)

When `|D_u|>eta`, the left side is zero and the same bound remains true.
No Poisson independence of the large-difference count was used. The
predictable lower rate is sufficient. If `T-r>=a_0>0` on the window,
the exponent is at most `-c_* (2 eta)^(-sigma) a_0^sigma(v-u)`.

## PRM3. Compatibility with the fixed small-jump approximation

The same diagnostic survives the SCI-type scalar approximation in which
the first kernel is lambda-stable and the second equals lambda below
the physical increment cutoff e and Lambda above e.

For PRM1, the second phase characteristic exponent differs from
`Lambda kappa_sigma A_t |xi|^sigma` by a nonnegative error bounded by

    (Lambda-lambda)/(2-sigma) * xi^2 * e^(2-sigma)
                                      * integral_0^t (T-r)^2 dr.

This follows from `1-cos z<=z^2/2`. At the fixed natural frequency
`xi=1/r_t`, the error tends to zero with e. Thus PRM1.1 holds with
`Delta/4` for every sufficiently small e, uniformly over joint couplings.
No passage of a rough state-dependent coupling law to a limit is used.

For PRM2, the tail calculation is unchanged whenever both optimized
tail cutoffs R and R-rho lie above e. A sufficient uniform condition is

    2 eta >= e (T-u)(1-q)/q,
    q=(lambda/Lambda)^(1/(1+sigma)).

Indeed `rho=2 eta/(T-r)` then gives `R-rho=q rho/(1-q)>=e`
throughout the window. Under this condition PRM2.2 holds unchanged.
The macroscopic width is fixed before the microscopic cutoff is sent
to zero, just as in SCI.

## Exact scope

PRM1 rules out uniformly tiny deterministic-time phase discrepancy for
this unequal constant-kernel pair, even with noncoadapted couplings.
PRM2 strengthens the old independent-residual small-path calculation to
every causal Levy coupling of the specified unequal marginals. Both
are quantitative limits on a proposed HOLDING step after capture.

They do not exclude every renewal using different phases, a contraction
of another full kinetic metric, endpoint couplings of two starts of the
SAME kernel, or the requested Holder estimate. In particular they are
not an admissible full-target counterexample. BC25's missing renewal
estimate and the unrestricted mathematical target remain unresolved.
