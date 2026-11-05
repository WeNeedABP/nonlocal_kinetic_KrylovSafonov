# Full-law quadratic spatial dispersion above order one

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Auxiliary lemma, author checked; independent review requested.** This removes
the first-large-jump killing restriction from one available quadratic input
to WES when `1<sigma<2`. It does not require a full stable second moment and
does not prove projected UI or the target estimate.

## FQD1. Statement

Let `(X,V)` and `(Y,W)` be independent actual kinetic processes, with
`dX=Vdt`, `dY=Wdt`, nonexplosive cadlag pure-jump velocities, zero compensated
drift under symmetric truncation, and predictable increment-even compensator
densities bounded above by `Lambda |w|^(-1-sigma)`, where `1<sigma<2`.
Assume bounded initial velocities. A lower ellipticity bound is not needed
for this lemma. Let tau<=T be any additional common stopping time.

For every smooth nonnegative even spatial probability density phi_delta,

    E int_0^tau phi_delta(X_t-Y_t)|V_t-W_t|^2dt
       <=C_(sigma,Lambda,R0)(1+T).                    (FQD1.1)

The constant is independent of delta and the shape of phi_delta. No endpoint
second velocity moment is asserted. The theorem assumes the actual process
and its ordinary stopped semimartingale formula; it does not construct a
rough limiting martingale problem.

## FQD2. Linear velocity test and removal of localization

Put `D=X-Y`, `A=V-W`, and

    Theta_delta(z)=int_0^z phi_delta(y)dy,
    H_delta(D,A)=Theta_delta(D) A.

Then `|Theta_delta|<=1/2`. The transport derivative of H_delta is exactly
`phi_delta(D) A^2`, while its full velocity jump generator is zero: H is
linear in each velocity, the small increments cancel under symmetric
compensation, and the large-increment first moment is absolutely integrable
because sigma>1. Position has no jumps, so no mixed jump term appears.

Choose any `q in (1,sigma)`. The stable upper bound and evenness imply

    |L (1+|v|^2)^(q/2)|<=C_q.

Indeed the usual centered second-difference split at a multiple of1+|v|
gives C(1+|v|)^(q-sigma)<=C. The resulting stopped Lyapunov estimate gives
uniform q-moment bounds for the velocities at every bounded stopping time,
including velocity-exit overshoots. Apply it to each member of the pair.

Localize the pair by exits from increasing velocity balls, and stop also
at tau. Up to each such stop, the smooth-test formula, with a further bounded
test approximation if needed, gives

    E int_0^(tau_n) phi_delta(D_t) A_t^2dt
       = E[Theta_delta(D_(tau_n))A_(tau_n)]
                        -E[Theta_delta(D_0)A_0].      (FQD2.1)

Large stopping jumps are retained. Their first moments are controlled by the
q-moment estimate; deleting them would be unnecessary and incorrect. Since
H is bounded in magnitude by |A|/2, those same q moments make the endpoint
terms uniformly integrable. Nonexplosive cadlag paths are bounded on each
compact time interval, so the localized endpoints converge to the actual
stopped endpoint. The nonnegative transport integrals increase monotonically.
Passing to the limit yields

    E int_0^tau phi_delta(D_t) A_t^2dt
       =E[Theta_delta(D_tau)A_tau]-E[Theta_delta(D_0)A_0]
       <=(1/2)E|A_tau|+(1/2)E|A_0|<=C(1+T).          (FQD2.2)

This proves FQD1.1. The argument uses a moment exponent strictly between1
and sigma, never a second moment. Independence makes the pair compensator
ordinary, but the same calculation works for any coupling whose individual
velocities retain these integrable martingale characteristics.

## FQD3. Surviving laws and the WES interface

If mu_t is the surviving law of one such process under a stopping/killing
rule, take independent copies and stop at the first killing. Their product
law before that time gives

    int_0^T int int phi_delta(x-y)|v-w|^2 dmu_t(x,v)dmu_t(y,w)dt
       <=C(1+T).                                    (FQD3.1)

The unrestricted full law is included by taking no killing. Thus p=2 is a
valid WES1 dispersion input for the full actual law whenever sigma>1, and
`p=2<1+sigma` gives its positive spatial correlation exponent. The joint
weighted tests used by JWP/JOC have bounded transport derivatives, so their
separate common-time chain-rule hypotheses are unchanged by this observation.

For an arbitrary boundary-killed reference measure, the weighted-center
equations still have the boundary loss issue identified in repaired SCE.
FQD3.1 alone does not repair that issue or expand the allowed WES reference-law
scope. It only removes the need to kill large jumps in the quadratic pair
dispersion input for the global full law above sigma1.

The frozen WES source and audit are left unchanged. This is a separate
extension of that input, not an unrecorded change to their hypotheses.
