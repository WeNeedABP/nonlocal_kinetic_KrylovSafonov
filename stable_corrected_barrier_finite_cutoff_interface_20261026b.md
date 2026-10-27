# Finite-cutoff polarity and the strict-cost contradiction from a corrected stable barrier

Date: 2026-10-27. Author: `/root/clock_hessian`.
Provenance: `/root/entropy_flux` developed the current high-contrast transport correction and arbitrary-coupling perturbation split, following an earlier tentative correction idea discussed by the author with `/root`. The weighted additive potential is due to `/root/clock_hessian/general_prior_passive`. The author supplies the finite-cutoff stopping and measurable-selection interfaces below; that child independently reconstructed the capped finite-rate stopping argument before this writeup.
Status: proved interface conditional on the explicit barrier hypotheses in SCF1. It does not by itself establish those hypotheses. No counterexample to the repository's Holder target is asserted.

## SCF1. The precise barrier input

Fix `0<sigma<2`, `m=1+sigma`, `0<p<min(1,sigma)` and a contrast parameter `0<epsilon<1`. Let

    nu(dw)=c_sigma |w|^(-1-sigma)dw,
    rho(Y,W)=|Y|^(1/m)+|W|.

Joint mark measures may have null coordinates and need not have joint central symmetry. Their nonzero-coordinate marginals are `epsilon nu(du)` and `nu(dw)`. The relative convention is

    Y'=W,    Delta W=u-w.

For a cutoff `eta>0`, replace the two marginals by their restrictions to `|u|>eta` and `|w|>eta`. Both are even finite measures. Their coordinate linear compensations integrate to zero; the finite action is therefore the raw-jump action.

Assume there is a function `U` with the following properties:

1. `U` is positive and continuous off the origin, with

       c_U rho^(-p)<=U<=C_U rho^(-p).                         (SCF1)

   Give it value `+infinity` at the origin. Its velocity derivatives through order two are continuous off the origin. It is continuously differentiable in `Y` when `Y!=0`, and absolutely continuous in `Y` across zero at every fixed nonzero `W`.

2. On each compact kinetic annulus `ell<=rho<=R`, its transport derivative is bounded by

       |W U_Y(Y,W)| <= C_(ell,R) [1+|W| |Y|^(-p/m)],          (SCF2)

   for `Y!=0`. The velocity derivatives are bounded on that annulus. A cutoff-supported cusp of the form

       -sgn(W)sgn(Y)|W|^(-m)|Y|^(1-p/m)
          chi(|Y|/|W|^m)

   added to the smooth additive potential satisfies this regularity condition. Where `W=0,Y!=0`, that cusp is identically zero locally.

3. For every fixed `0<ell<R`, there is `eta_U(ell,R)>0` such that for every `0<eta<=eta_U`, EVERY finite joint measure with the truncated marginals above satisfies

       W U_Y + integral [U(Y,W+u-w)-U(Y,W)] Pi_eta(du,dw)
           <=0,     ell<rho<R, Y!=0.                        (SCF3)

   The integral is finite at these source points. No pointwise action at `Y=0,W!=0` is assumed.

The intended construction is `U=P+K epsilon^(1/m)Q`. Its small-coordinate perturbation and transport-correction estimates must prove SCF3 directly for truncated marginals. One must not apply a bounded-positive-cost truncation lemma to the singular receiving values of `U`. Comparing the truncated additive baseline with its full baseline is harmless on a fixed annulus: its omitted small marks have action bounded by `C_(ell,R) eta^(2-sigma)`, using the local velocity Hessian of `U`.

## SCF2. Actual finite processes with arbitrary Borel controls

Let a Borel joint kernel `Pi_eta(z,du,dw)` have exactly the two truncated marginals. Its mass is at most their summed mass

    M_eta=(1+epsilon)nu(|w|>eta)<infinity.

Pad it by a null-null atom to mass `M_eta`. At the events of a Poisson clock of that constant rate, sample a mark from the normalized Borel kernel and make the relative velocity jump `u-w`. Between proposals, keep `W` constant and evolve `Y'=W`. This defines an actual nonexplosive process by recursion. A Borel probability kernel on Euclidean mark space can be sampled by the nested-cube construction recorded in AST6; countably many fixed candidate kernels are even simpler.

The same construction permits predictable dependence on earlier proposals. All arguments below use only the conditional jump kernel and the uniform proposal rate. No density of the relative state, limiting rough process, or joint symmetry is assumed.

Fix `rho(z_0)>0`, `0<ell<rho(z_0)<R`, and `T<infinity`. Stop at the first inner entry `rho<=ell`, first outer exit `rho>=R`, or time `T`, denoting the common stop by `tau`. Overshoots in velocity are retained.

## SCF3. Capping and crossings of the spatial axis

Choose `B>C_U ell^(-p)` and define the bounded continuous function

    U_B=min(U,B),    U_B(0)=B.

It agrees with `U` on every pre-stop state. At those states its transport derivative is unchanged, whereas every receiving value has only decreased. Consequently the finite generator of `U_B` is at most that of `U` wherever `Y!=0`.

There is no missing local-time term at `Y=0`. On each constant-velocity flight, `U_B(Y+tW,W)` is absolutely continuous, because `p/m<1`. If `W=0`, it is constant. Otherwise the singular part of the variation is bounded by

    C_(ell,R) integral |W| |Y+tW|^(-p/m)dt
      <= C_(ell,R) integral_(-R^m)^(R^m) |y|^(-p/m)dy,

for the portion of that flight before `tau`. This is finite, uniformly per flight. The regular part is bounded by `C_(ell,R)T`. The number of flights has expectation at most `1+M_eta T`, so the complete transport variation is integrable for each fixed `eta`. Its bound may depend on `eta`; uniformity is unnecessary.

During a flight with `W!=0`, an axis crossing occurs at one specified time. Conditional on the preceding proposal history, the next exponential proposal time has no atom at that crossing. A countable union over proposals shows that almost surely no proposal occurs at `Y=0` before the stop. A flight with `Y=W=0` cannot occur before the inner stop. Hence SCF3 applies at almost every physical time; its exceptional source slice creates no generator contribution.

The capped jump martingale is a true martingale up to `T`: its integrand is bounded by `2B` and the proposal rate is finite. The pathwise chain rule over the finitely many flights and jumps, followed by expectation, therefore gives

    E U_B(Z_tau) <= U(z_0).                                  (SCF4)

This proof can equivalently be localized by the transport variation and then passed to the limit. It does not need a uniform-in-eta occupation estimate for the cusp.

On every inner landing, including a hypothetical direct landing at the origin,

    U_B(Z_tau)>=c_U ell^(-p).

Nonnegativity and SCF4 imply the uniform estimate

    P(inner entry before outer exit and time T)
       <= (C_U/c_U)(ell/rho(z_0))^p.                        (SCF5)

This holds for all `eta<=eta_U(ell,R)` and all the Borel controls just described. It is a finite-cutoff estimate; no passage to a limiting coupled process is needed.

## SCF4. A hypothetical strict homogeneous cost supplies measurable finite controls

Assume, toward contradiction, that a fixed function `G` is continuous, nonnegative, kinetically homogeneous of degree

    0<beta<min(1,sigma),

is `C^1_Y C^2_W` off the origin, and satisfies

    a_G rho^beta<=G<=b_G rho^beta.                           (SCF6)

Suppose that at every nonzero state SOME full joint Levy measure with the two original constant marginals satisfies

    W G_Y + J_Pi G <= -c_G rho^(beta-sigma).                 (SCF7)

Here `J_Pi` uses coordinate compensation. The selection of these full measures need not be Borel.

Fix a compact annulus `ell<=rho<=R`. AST4, `arbitrary_signed_coupling_sci_truncation_20261026b.md`, Git blob `b231c14ca0d80ace0d43e32e45cc720266733a35`, proves the uniform coordinate-truncation bound for this fixed cost. Its proof requires only the marginal upper bounds and evenness; reflecting the difference convention changes nothing. Thus, for all sufficiently small `eta`, at each annulus point some finite joint measure with the truncated marginals has action at most

    -(3c_G/4)rho^(beta-sigma).                              (SCF8)

Here is a measurable selection argument that uses only the CONSTANT marginal pair of this diagnostic. Let `mu_0=epsilon nu 1_(|w|>eta)` and `mu_1=nu 1_(|w|>eta)`, with masses `m_0,m_1`, and let `M=m_0+m_1`. Define probability measures

    bar_mu_i=mu_i/M+(1-m_i/M)delta_0.

The space `C_eta` of probability couplings of these two fixed measures is compact and metrizable for weak convergence: fixed marginals make it tight, and the marginal constraints are weakly closed. Therefore it has a countable dense subset `{gamma_j}`. Every finite joint measure above, padded at null-null to mass `M`, belongs to `M C_eta`.

For fixed source `z`, the objective

    W G_Y(z)+M integral [G(Y,W+u-w)-G(z)]gamma(du,dw)

is continuous on `C_eta`. The integrand is continuous and bounded by `C_z(1+|u|^beta+|w|^beta)`. The fixed marginals have finite beta moments, and their tails give uniform integrability over the coupling space; this justifies weak continuity for the unbounded integrand. For each fixed `gamma_j` the same objective is continuous in `z` on the annulus by dominated convergence. Choose the first `j` for which it is at most `-(c_G/2)rho^(beta-sigma)`. Density and SCF8 ensure existence, and the first-index rule is Borel. Outside the annulus choose any fixed coupling of the padded marginals.

This constructs an actual finite process of SCF2 with

    A_eta G <= -(c_G/2)rho^(beta-sigma)

throughout the annulus. In particular SCF7 alone is sufficient here; a separate assumed measurable full-coupling selector is not needed.

## SCF5. The strict-cost contradiction

Fix a nonzero start `z_0`. Choose `R>rho(z_0)` so large that

    G(z_0)/(a_G R^beta)<=1/4.

For each sufficiently small `ell`, choose `eta` small enough for BOTH SCF3 and the cost construction of SCF4. Stop the resulting finite process as in SCF2. Cap `G` above a number exceeding `sup_(rho<=R)G`; receiving capping only lowers its action and preserves an outer landing value at least `a_G R^beta`. The ordinary finite-flight chain rule, or localization followed by monotone convergence, gives

    E min(G(Z_tau),B_G)
        +(c_G/2) E integral_0^tau rho_s^(beta-sigma)ds
            <=G(z_0).

Since `beta<sigma` and `rho<R` before stopping,

    E tau <= B_0:=2G(z_0)R^(sigma-beta)/c_G,
    P(outer exit before the common stop)<=1/4.

Choose the FIXED time `T>=4B_0`. The event of reaching time `T` without an earlier geometric stop has probability at most `E tau/T<=1/4`. Therefore

    P(inner entry before outer exit and time T)>=1/2.       (SCF9)

Classify ties at time `T` as time failures; this only makes the estimate conservative. But SCF5 bounds the same inner event by `(C_U/c_U)(ell/rho(z_0))^p`, which tends to zero as `ell` tends to zero. This is a contradiction.

Consequently the barrier hypotheses SCF1--SCF3 exclude every cost in SCF6--SCF7, even if its proposed full coupling choices were only pointwise. The proof uses different finite policies and different cutoffs at different inner radii, which the uniform barrier bound explicitly permits.

## SCF6. Scope

The result is conditional only on producing the corrected barrier with SCF3 at the selected fixed stable order and contrast. Once that is proved, it excludes the displayed globally coercive, strictly negative homogeneous-cost strategy for that constant marginal pair. An all-kernel certificate for an ellipticity class containing this pair would therefore be impossible within this strategy.

This does not contradict regularity for either constant kinetic stable equation, and it does not refute the repository's universal interior Holder statement. It does not exclude other coupling costs, local or time-dependent coupling constructions, noncoadapted arguments, or analytic methods. No original PDE solution is constructed here, and no limiting rough pair law is claimed.
