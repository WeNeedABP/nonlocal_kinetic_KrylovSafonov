# Actual high-velocity excursion limit through the first return to a fixed core

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **HVL26**, version 1.
Status: complete actual-path candidate; independent audit requested.
This completes OEX's stated semigroup-limit obligation, not its ordinary
entrance-law or affine-pressure counterexample.

## 1. Fixed full natural law and conclusion

Use OEX26 v1, be5996751ee88707cf1c429bb34c746be1411a80:
the SAME constant original row q=1, stable measure
nu_d(dw)=|w|^(-d-sigma)dw, and natural ground

    g(v)=c_g<v>^(-m),   m=d+sigma,   0<sigma<2.

The actual velocity jump multiplier is g(v+w)/g(v), with its full
canonical drift. Position satisfies X'=V. The conservative natural
law is the already constructed smooth law; no new rough-row
existence assertion is needed.

Put

    kappa_infty=(1/c_g)int g(u)du.

Fix a finite horizon H, a compact set K contained in R^d\{0}, and
initial phases (Dx,Dv), with v in K and x in a fixed compact set.
Let tau have exponential rate kappa_infty. Then

    (V_s/D, X_s/D)_(0<=s<=H)
          => (v 1_(s<tau), x+(s wedge tau)v)_(0<=s<=H), (HVL1)

in the Skorokhod topology for velocity and the uniform topology for
position. The convergence is uniform over those compact initial
sets in the corresponding bounded continuous test formulation.

This is an actual conservative-law limit. It retains the receiving
mass returning to scaled velocity zero. The proof below controls
that mass directly, not merely by OEX's tests vanishing near zero.

## 2. Stopped core, bad marks and small relative marks

Choose eta_0>0 so the closed eta_0-neighborhood K^+ of K stays
away from zero and is bounded. Choose a fixed delta>0 much smaller
than dist(K^+,0). For each initial v, stop the pre-core construction
when V/D exits the eta_0-tube about v, or when a bad mark occurs.

Fix a physical core radius R. For D sufficiently large, while
V/D belongs to K^+, every receiving mark |u|<=R has size >delta D.
Its rate is

    lambda_R(z)
      =int_(|u|<=R) [g(u)/g(z)] |u-z|^(-m)du.

Uniformly for z/D in K^+,

    lambda_R(z) -> kappa_R
          :=(1/c_g)int_(|u|<=R)g(u)du.              (HVL2)

Indeed |u-z|^(-m)/g(z)->1/c_g uniformly on the fixed core.
The corresponding receiving measures converge in total variation
to c_g^(-1)g(u)1_(|u|<=R)du.

IMPORTANT: this core channel is defined only on the STOPPED pre-core
region away from zero. It is not asserted to be a globally finite
channel once the sender enters the core; its raw small-mark rate
there would be infinite. After the first core reception we use the
unchanged full natural law.

Call a mark bad if |w|>delta D and its receiver satisfies |u|>R.
While the sender is in D K^+ its complete rate obeys

    lambda_bad(z)
       <=C_(K,delta)int_(|u|>R)g(u)du=:a_R,
    a_R ->0 as R->infinity.                         (HVL3)

This follows from |u-z|^(-m)<=C_delta D^(-m) and
g(z)>=c_K D^(-m). No incoming tail is deleted in the actual law;
these marks are events whose probability will be bounded.

The remaining marks have |w|<=delta D. Pairing the original even
row gives their canonical natural drift

    b_(delta D)(z)
      =int_(|w|<=delta D)w[g(z+w)/g(z)-1]nu_d(dw).

All points z+w remain at distance comparable to D from zero.
The logarithmic ground derivative there is O_K(D^(-1)), so

    |b_(delta D)(z)|/D<=C D^(-sigma),
    D^(-2)int_(|w|<=delta D)|w|^2
                           [g(z+w)/g(z)]nu_d(dw)
                        <=C D^(-sigma).             (HVL4)

Constants may depend on the fixed delta and K. The first bound
uses cancellation of the original even multiplier; the natural
multiplier itself is not declared even.

Up to the pre-core stopping time, the scaled compensated small-mark
martingale therefore has quadratic expectation O(H D^(-sigma)).
Its drift has total size O(H D^(-sigma)). Doob's inequality gives,
for every fixed eta>0,

    P(sup small-segment |V_s/D-v|>eta)
                           <=C_(H,eta)D^(-sigma).   (HVL5)

One may apply this to the conservative small process stopped on
leaving the tube. Exact finite-channel killing by the core and bad
rates only decreases these upper probabilities. Tube exit through
small evolution is included in HVL5.

## 3. The actual first-core clock

Before the stopped bad event or tube exit, the actual law splits
exactly into the small process plus its finite core and bad receiving
channels. This is an exact bounded-rate decomposition on that stopped
region, not a physical approximation.

For fixed R, let

    e_(D,R)=sup_(z/D in K^+) |lambda_R(z)-kappa_R| ->0.

The probability of a bad mark before H and before the pre-core stop
is at most H a_R. The small-path tube-exit probability is o_D(1).
The finite core channel may be coupled, on this stopped region, to
a constant-rate Poisson clock of rate kappa_R, with mismatch
probability at most H e_(D,R). This is the usual common-rate
thinning construction using a common uniform mark. It introduces
only an auxiliary clock, not a changed actual process. Complete
the auxiliary clock arbitrarily after a bad stop; that stop is
already counted as an error event.

Equivalently, the no-channel killed-small survival formula is
E exp(-int(lambda_R+lambda_bad)), with the same stopped small path.
HVL2--5 bound it between the corresponding exponential survival
functions, up to the stated errors. Either construction identifies
the first-core time on the good event.

Thus, apart from a probability at most

    H a_R+H e_(D,R)+o_D(1),                           (HVL6)

the actual scaled velocity remains within eta of v up to a first
core reception whose clock agrees with an independent rate-kappa_R
exponential time, and no other macroscopic mark has occurred.

No future-survival-conditioned parent law is used. The pre-core
state and every channel rate are actual and adapted.

## 4. What happens after core reception

At that actual reception the velocity belongs to |u|<=R. From every
such state, for every fixed eta>0,

    sup_(|u|<=R)
       P_u^g(sup_(s<=H)|V_s|>eta D) ->0.             (HVL7)

Here is a full-law proof. The exact ground likelihood relative to
the original additive stable process, stopped at its first exit
from B_(eta D), is

    [g(V_stop)/g(u)] exp(-int_0^stop (L_1 g/g)(V_s)ds).

The ground potential is bounded. Also g(u) is bounded below on the
fixed core and g is globally bounded. Therefore the natural exit
probability is at most C_(R,H) times the original stable exit
probability. The latter is O_(R,H,eta)(D^(-sigma)) by the full stable
maximal estimate. This already proves HVL7.

Keeping the extra g(V_exit)<=C(eta D)^(-m) gives the stronger
O(D^(-d-2sigma)) bound when desired. Only convergence to zero is
needed here. The stopping likelihood is the actual bounded-potential
ground change, not an unnormalized semigroup replacement.

By the strong Markov property at core reception, HVL7 applies to
the actual remaining horizon uniformly in the random receiving
velocity and receiving time. Thus after that reception the entire
scaled velocity path stays near zero with probability tending to
one. This also controls all later receiving tails and any possible
new high excursion within the fixed horizon.

## 5. Path and semigroup convergence

For fixed R and eta, combine HVL5--7. On the good event, before
the coupled exponential time the scaled velocity stays within eta
of v; afterward it stays within eta of zero. The one core jump has
scaled receiving velocity at most R/D. The integrated position
therefore differs from

    x+(s wedge tau_R)v

by at most H times the velocity approximation error, uniformly
in s, where tau_R has exponential rate kappa_R.

The error probability has limsup as D->infinity at most H a_R.
Now send R->infinity, so a_R->0 and kappa_R->kappa_infty.
Finally send eta->0. This proves HVL1. The constants and bounds
are uniform over v in K and compact x. The possible event that
the exponential time exceeds H is retained; it is exactly the
surviving high-velocity portion of the limit.

In particular, for every bounded continuous spatial payoff Phi,

    U_D(H;Dx,Dv)
      :=E_(Dx,Dv)^g Phi(X_H/D)
        -> E Phi(x+(H wedge tau)v),                  (HVL8)

uniformly on compact x and v away from zero. The same assertion
holds for a bounded continuous time-averaged spatial payoff:

    E [1/(H_2-H_1) int_(H_1)^(H_2) Phi(X_s/D)ds]
       -> 1/(H_2-H_1) int_(H_1)^(H_2)
                                  E Phi(x+(s wedge tau)v)ds. (HVL9)

These follow from uniform position convergence on the good event,
boundedness of the payoff, and uniform continuity on the compact
region visited by the limiting paths. No assertion of uniform
continuity of Phi on all of R^d is needed.

## 6. Exact advance and remaining ordinary-law gate

OEX2--3 proved only the away-from-zero generator asymptotic.
HVL1--9 now justify its candidate conservative one-return path
picture and its fixed-gap terminal/time-averaged spatial semigroup
consequence for high initial velocities.

This does NOT yet provide the rare high-velocity entrance submeasure
from a compact-X eta-born ordinary process required in OEX Section 5.
Nor does it control that ordinary law's affine regression coefficients
or its damping E[b^T Gamma_Q(V)b]. Those are still separate obligations.

The conclusion is a method calibration for one fixed row and scaled
remote rewards. It is not a counterexample to native two-color
communication or to any fixed-tuple Holder estimate.

## 7. Sources and provenance

The complete OEX26 v1, be5996751ee88707cf1c429bb34c746be1411a80,
was read before this proof. The natural ground conventions and
bounded potential are those of NLA and OEX. The bounded-start
ground stopping argument is the inherited NML actual-path estimate,
4e3c82f3e99140dcb5623cce6f500514d923e758; only its elementary
bounded-core version is used here.

Root proposed the direct stopped core-channel route. The author
reconstructed its finite-channel legality, small canonical drift,
clock coupling and post-core passage. Challenge independently
checked the full tail bound and emphasized that the core channel
must STOP before entering the core. Its review before this freeze
is disclosed; an independent written audit is still required.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
