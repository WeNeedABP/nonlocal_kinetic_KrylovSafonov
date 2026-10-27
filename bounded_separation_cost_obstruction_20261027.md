# High contrast also excludes bounded nondegenerate separation costs

Date: 2026-10-27. Author: `/root/recover_obstruction`.
Provenance: derived while independently recovering and auditing the complete
SBP--HAP--SCF--NHC--QST chain. The parent separately checked the changed
parameter order. A further independent audit is requested.
Status: a sharpening of the global coupling-cost obstruction, not a
counterexample to the saved kinetic Holder problem.

## BSC1. Precise input and conclusion

Fix a stable order `0<sigma<2`, put `m=1+sigma` and

    rho(Y,W)=|Y|^(1/m)+|W|,
    nu(dw)=c_sigma |w|^(-1-sigma)dw.

Use relative transport `Y'=W` and relative jump `u-w`. The nonzero
coordinate marginals are the constant pair `epsilon nu(du),nu(dw)`;
null coordinates, arbitrary joint dependence and noncentral joint
measures are all allowed. Actions use the original coordinate linear
compensations. Choose `epsilon>0` sufficiently small for the audited
corrected-barrier theorem and also `epsilon<3^(-sigma)`.

The load-bearing input is QST,
`qualitative_signed_truncation_proper_cost_20261026b.md`, Git blob
`1a622736c88f555a70c43ee4dca62766feb2fc0c`, particularly its qualitative
uniform truncation lemma QST2, finite-cutoff inner-entry bound QST4,
unequal-tail survival estimate QST6, and finite near-minimizer construction.
The full QST source and its complete dependency chain were read before
this extension. QST's existing independent audit is Git blob
`4c486b06329e0cbfca02a36d897750695a3eb2fe`.

There is NO function G satisfying all of the following:

1. G is continuous on the full phase plane, nonnegative, and G(0,0)=0.
2. G is C1 in Y and C2 in W off the origin, with these derivatives
   jointly continuous there, and for some `0<beta<sigma`,

       G(z)<=C(1+rho(z)^beta).

3. For SOME finite R>0 there is a positive separation floor

       a_R:=inf_(rho(z)>=R) G(z)>0.                    (BSC1)

4. At every off-origin source,

       inf_Pi [W G_Y+J_Pi G]<=0.                     (BSC2)

No attainment or measurability of a full-joint minimizer is assumed.
The threshold on epsilon depends only on sigma and the chosen fixed
auxiliary barrier exponent. It does not depend on G, beta or R.

## BSC2. The changed parameter order

Fix R from BSC1. By continuity at the origin and G(0)=0, choose a
nonzero starting point z0 with `rho(z0)<R` and

    G(z0)<=a_R/8.                                    (BSC3)

This replaces QST's use of properness to choose a large R AFTER a
fixed starting point. No behavior of G at infinity beyond BSC1 and
the stated growth bound is needed.

For the finite marginals truncated below eta<R, the original unequal
stable tails give, for EVERY joint plan,

    Pi_eta(|u-w|>2R)>=kappa R^(-sigma),
    kappa=(2c_sigma/sigma)(3^(-sigma)-epsilon)>0.

Before outer exit, each such mark forces outer exit. Therefore the
first inner-or-outer geometric stop tau_g obeys

    P(tau_g>=T)<=exp(-kappa R^(-sigma)T).             (BSC4)

Choose a fixed finite T so that the right side is at most1/4. Next
choose d>0 so that `2dT<=a_R/8`. These choices depend on G and R but
are made before the inner radius ell decreases.

For each `0<ell<rho(z0)`, QST's qualitative truncation and countable
dense fixed-marginal coupling selection give a Borel finite control
with `A_eta G<=2d` on `ell<rho<R`, for all sufficiently small eta.
Choose eta after ell and d, also small enough for the uniform corrected
barrier estimate and eta<R. This is an actual finite proposal process;
no limiting rough pair or full measurable optimizer is postulated.

## BSC3. Contradiction with the corrected barrier

Choose a finite cap B above both `sup_(rho<=R)G` and a_R. Such a cap
exists by continuity on the compact phase ball. It leaves all pre-stop
source values and derivatives unchanged, decreases receiving values,
and retains a receiving payment at least a_R at every outer landing,
including overshoots. Finite-flight Dynkin at
`tau=tau_g wedge T` gives

    E min(G(Z_tau),B)<=G(z0)+2dT<=a_R/4.

Thus outer exit strictly before T has probability at most1/4. Equation
BSC4 bounds the event of no geometric stop strictly before T by1/4,
including a geometric stop exactly at T through the left-limit version.
Every remaining path enters `rho<=ell` before the outer radius and
strictly before T. Its probability is therefore at least1/2.

But the corrected singular barrier, applied to this same finite
control and cutoff, gives

    P(inner entry before outer exit and T)
        <=C (ell/rho(z0))^p,

where `0<p<min(1,sigma)` and C are fixed independently of ell and the
selected control. Sending ell to zero yields a contradiction. This
proves BSC1--BSC2 cannot hold together with the other hypotheses.

## BSC4. Scope and relation to the earlier proper-cost theorem

In particular the obstruction covers bounded smooth-off-origin costs
comparable to `min(rho^beta,1)`, and more generally any bounded cost
vanishing at the origin with a uniform positive floor outside one ball.
The growth premise is automatic for bounded costs; the specific local
vanishing exponent need not be supplied to this argument.

QST's final scope paragraph correctly says bounded costs lie outside
THAT theorem's properness hypothesis. The present note supersedes
that exclusion only for bounded costs satisfying BSC1 and G(0)=0.
It does not exclude every bounded or nonproper cost: for example a
cost that degenerates again along states escaping to infinity need
not have the required outer-landing payment. No change is made to the
frozen QST source or its audit.

This rules out another natural global coadapted separation-cost class
at sufficiently high contrast for every fixed stable order. It gives
neither a numerical contrast threshold nor a contrast-two conclusion.
It does not construct an irregular PDE solution. Time-dependent or
local costs, enlarged-state/memory constructions, noncoadapted methods,
solution-specific color arguments and analytic regularity proofs
remain outside this obstruction. The complete saved target remains open.
