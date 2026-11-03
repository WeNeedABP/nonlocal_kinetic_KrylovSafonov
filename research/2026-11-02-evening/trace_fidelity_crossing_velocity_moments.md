# Individual velocity tails at fidelity-surviving crossings

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.

This is a consequence of UCR's uniform conditional COUNT potential.
It pays individual velocities, not just their difference, at actual
opposite-color crossings. A compact-threshold algebraic consequence is
recorded separately below; it is not a claim that a stopped moment
matrix is automatically a convex Hessian.

## FCV1. Actual fidelity-only stops and high-velocity counting

Use UCR5's two independent original sharp-profile paths, labels 0 and
1, bounded initial phase supports, and only the genuine individual
fidelity stops theta_i. Set `Theta=min(theta_0,theta_1)`. Fix K and
`alpha<=1/(4K)`. In the FSG clearance tube `|D|<=delta_K`, the relative
velocity satisfies `|W|>=a_K` before Theta.

For any fixed level `|z|<=delta_K/2`, UCR supplies a constant C_K,T
such that, at EVERY product-filtration stopping time S,

    E[N_z((S,Theta)) | F_S]<=C_K,T on {S<Theta}.    (FCV1)

It has no dependence on the position or velocity at S. All level visits
before Theta are transverse. Let r exceed twice the initial velocity
bound plus one, and set

    tau_(i,r)=inf{t:|V_i(t)|>r},
    tau_r=min(tau_(0,r),tau_(1,r)).

These are true first exits; their complete overshooting marks are
retained. The upper-row maximal estimate gives

    P(tau_r<=T)<=C Lambda T r^(-sigma).             (FCV2)

Any crossing at which `max(|V_0|,|V_1|)>r` occurs at or after tau_r.
At a positive individual exit tau_(i,r), condition on the entire i-th
path. The independent partner's spatial law is nonatomic at that fixed
positive time by PTC. Thus `D_(tau_(i,r))=z` has probability zero. The
same holds for the minimum tau_r. Alternatively adding one possible
visit at tau_r costs only P(tau_r<=T), and gives the same estimate.

Apply FCV1 at tau_r on `{tau_r<Theta}` and then use FCV2. It follows
that, uniformly over the displayed levels and over alpha,

    E sum_(t<Theta:D_t=z)
               1_(max(|V_0(t)|,|V_1(t)|)>r)
                          <=C_K,T Lambda T r^(-sigma). (FCV3)

The conditional count bound is what permits multiplication by the
small probability of reaching the high-velocity event. Applying a
crude BPT moment bound at its unbounded overshoot would not give FCV3.
No future event is placed into a jump compensator.

## FCV2. Crossing moments and marked linear tubes

Layer cake in FCV3 and the finite total count give, for every p<sigma,

    E sum_(t<Theta:D_t=z)
              [1+|V_0(t)|^p+|V_1(t)|^p] <=C_(K,T,p). (FCV4)

In particular for sigma>1,

    E sum_(t<Theta:D_t=z)
              [1+|V_0(t)|+|V_1(t)|] <=C_(K,T).     (FCV5)

No critical p=sigma moment, or first moment for sigma<=1, is asserted.
FCV3 also controls the common velocity `(V_0+V_1)/2`, by its elementary
bound by the maximum of the two individual magnitudes.

Let eta_delta be any nonnegative spatial probability density supported
on `[-delta,delta]`, with `delta<delta_K/2`. The weighted area formula,
Tonelli, and the uniform-in-level FCV5 imply, when sigma>1,

    E integral_0^Theta eta_delta(D_t)|W_t|
                 [1+|V_0(t)|+|V_1(t)|]dt <=C_(K,T). (FCV6)

There is uniform integrability as well. UCR bounds the unmarked tube
clock A_delta exponentially, while the original upper-row maximal
tail gives every moment below sigma for
`Z=1+sup|V_0|+sup|V_1|`. The marked clock is at most Z A_delta.
For any `1<p<sigma`, choose Holder exponents so that the required
moment of Z remains strictly below sigma. The exponential moments
of A_delta pay the conjugate exponent. Thus these marked clocks have
uniformly bounded p-th moments for every p<sigma.

On a buffered interval the PTC individual-death argument excludes
meeting atoms at the true fidelity exits. Continuous bounded tests
therefore pass from these marked tubes to the actual marked crossings
in L1. At an initial meeting retain the same outgoing initial fraction
as in FSG. No arbitrary Borel occupation-carrier trace is inferred.

## FCV3. Exact compact-threshold simplification of the average tag term

At one posterior point let velocities be v,v', tags B,B' in [0,1],
and write `W=v-v'`, `Bbar=(B+B')/2`, `DeltaB=B-B'`,
`chi=1_(v<a)`, `chi'=1_(v'<a)`. The symmetrized full moment-matrix
product per pair is

    C(a)=(W/2)(-v' B chi+v B' chi', B chi-B' chi').

Its average and difference parts are exactly

    C_av(a)=(Bbar W/2)(-v'chi+v chi', chi-chi'),
    C_dif(a)=(DeltaB W/4)(-v'chi-v chi', chi+chi').  (FCV7)

For EVERY pair v,v', on a fixed threshold strip `|a|<=L`,

    integral |C_av(a)| da <=C_L Bbar W^2,
    integral |C_dif(a)| da
       <=C_L |DeltaB||W|(1+|v|+|v'|).             (FCV8)

Here is the full first bound, which avoids an unnecessary extra
mean-velocity pressure moment. Assume v>=v'. Below v' both indicators
vanish. Above v they both equal one, and the vector is exactly
`(Bbar W^2/2,0)`. Between them it is
`(Bbar W/2)(v,-1)`. The straddling interval within [-L,L] has length
at most `min(W,2L)`. If it is nonempty then `|v|<=L+W`, and

    (1+L+W) min(W,2L)<=C_L W.

This proves the first bound; interchanging the pair handles W<0.
The second bound is the direct absolute estimate over a strip of
length 2L. Both components of the vector are retained.

## FCV4. Full-tail payment for the same alive binary posterior, sigma>1

Take the SAME fidelity-surviving spatial subprobability and its joint
posterior of `(V,I)`, with I the immutable binary tag. Smooth in x by
a nonnegative smooth COMPACTLY SUPPORTED probability density phi_e.
Its autocorrelation `g_e=phi_e*check(phi_e)` is a probability density
supported on `[-2e,2e]`. Choose `2e<delta_K/2`.

Let rho_e,j_e,P_e be the observed zeroth, first and second velocity
moments of that same alive subprobability. The second moment is locally
finite in spacetime at sigma>1 by the inherited local velocity-moment
bound. Disintegration is used only where rho_e>0; all current densities
are zero elsewhere. FCV7--8 give the exact integrated estimate

    integral_(|a|<=L) dt dx
      | [[P_e,-j_e],[-j_e,rho_e]]
                         (rho_(I,e)^{<a},j_(I,e)^{<a}) |
       <= C_L E integral_0^Theta g_e(D_t)
          [W_t^2+|W_t|(1+|V_0(t)|+|V_1(t)|)]dt
           + the same-color quadratic contributions
       <= C_(K,T,L).                               (FCV9)

The opposite-color linear term is exactly FCV6. The quadratic terms
for every pair are bounded by dropping survival and applying the
original H^p martingale product identity

    integral g_e(D_t)W_t^2dt
       =W_T G_e(D_T)-W_0 G_e(D_0)
                             -integral G_e(D_t)dW_t,

where `G_e'=g_e` and `0<=G_e<=1`. This is WCP6 and its proof works
for the compact density used here. Since 1<p<sigma is available, its
expectation and an H^p bound are uniform in e. No global second
velocity moment is needed.

Compact support of phi_e is intentional. A Gaussian tail outside the
clearance tube cannot simply be bounded by an ordinary expectation
of `|W|(1+|V|+|V'|)`, because that would require an unavailable second
stable moment. The positive compact observation avoids that incorrect
tail step and preserves the exact same-posterior algebra.

FCV9 pays the binary moment-matrix product for the same alive law on
full velocity tails, with fixed K and sigma>1. It does not assert that
this killed moment matrix is itself a Hessian; its momentum sinks and
true exit faces still require a construction such as CBL or another
explicit correction. It also does not estimate EMD's general source-age
tag: equal binary labels can have different values of that tag.

## Sources

* UCR: `root_uniform_crossing_restart_without_velocity_stop.md`,
  `ef151b6dc274e24aa4acc1c7bd1acc4ced13b291`, with entropy audit
  `entropy_audit_uniform_crossing_restart.md`,
  `e1b0c25e4702e59172aea1be833cf86341acc4cc`; the complete source
  was reread.
* FSG: `trace_individual_fidelity_stops_cross_current.md`,
  `945d82144d96b02ee4b5684f609d5de56c9c48b5`; PTC's exact source and
  deterministic-time nonatoms are recorded there.
* WCP: `../2026-11-02-window/rank_universal_weighted_crossing_pressure.md`,
  especially WCP1--2, read in full for the H^p scope and product identity.
* EMD: `../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md`,
  `0aeedd662db594d75d37730eaaa9f16e66bfd946`, for the full two-component
  posterior product reconstructed in FCV7.

The new tail inference is the first-individual-exit stopping argument
combined with UCR's radius-free conditional COUNT potential. The
fixed-threshold average-tag simplification is the exact elementary
algebra in FCV3. Neither is a signed source communication theorem.
