# A forecast overlap bound that survives small path entropy or true killing

**EFO29 v1, 18 November 2026.** An arbitrarily fine positive lower
bound persists on the *same reweighted populations*, provided their
total path-conditioning cost is below an explicit lag-dependent
threshold. This is a quantitative version of a missing transfer in
JOC29. The exponent threshold at a lag tending to zero is recorded
below.

Let \(P_0,P_1\) be original kinetic probability laws as in SFB29,
with bounded starting phases, arbitrary predictable increment-even
multipliers in \([\lambda,\Lambda]\), the true stable tails,
\(X'=V\), and no continuous martingale or symmetric-truncation
drift in velocity. Each law runs on \([0,H]\). Fix
\(I=[a,b]\subset(0,H]\), an output cube \(K\) of positive volume,
and \(0<u\le u_0<\infty\). Let \(Q_i=P_i(\cdot\mid C_i)\) for
**one fixed full-path event per color**, \(p_i=P_i(C_i)>0\).
In particular, the events are the same for every observation time
\(t\in I\). Write \(\mu^i_{t,u}\) for the \(Q_i\)-law of the actual
forecast \(F_{t,u}=X_t+u V_t\).

There exists a structural \(0<\gamma<\sigma\), \(\sigma=2s\).
Write \(D=d+\sigma\), let \(\phi(z)=(1+|z|^2)^{-D/2}\), and let
\(\phi_r(z)=r^{-d}\phi(z/r)/\int\phi\). For \(0<r\le1\),
\[
 \int_I\int_K\min_i(\phi_r*\mu^i_{t,u})(y)\,dy\,dt
 \ \ge\ r^\gamma
       \left[c-C\,L_\gamma(u)\sum_i\log(1/p_i)\right],              \tag{1}
\]
where \(c>0\) depends on the fixed starts, strip, cube and \(u_0\)
but not on \(u,r,p_i\), and
\[
 L_\gamma(u)=\int_0^H \tau^{-\gamma/\sigma}(u+\tau)^{-\gamma}d\tau .
                                                                        \tag{2}
\]
If the original laws are instead killed at genuine stopping times
and the unnormalized alive submeasures are used, the same result
holds with \(\sum_i P_i(\text{removed by }H)\) in place of the
entropy. Initial removals may be counted once as well. Different
colors may use different events or stopping rules.

## A strict positive test on the entire forecast space

The SFB29 test construction gives \(A,c_1>0,\ \beta=d+\gamma\)
such that every even admissible row satisfies everywhere
\[
 L_q\phi(z)+\tfrac A\sigma[\beta\phi(z)+z\cdot\nabla\phi(z)]
                             \ge c_1\phi(z).                         \tag{3}
\]
Here no compact cutoff of \(\phi\) is required. For a direct check
put \(\beta=D-e\). For \(R=|z|\) large, paired jumps of size \(<R/2\)
contribute at worst \(-C R^{-D-\sigma}\) by the Hessian bound.
On the exterior, evenness permits the unpaired expression; arrivals
in the fixed unit ball contribute at least \(c\lambda R^{-D}\)
and the discarded sending term costs at most \(C R^{-D-\sigma}\).
Thus \(L_q\phi\ge c'\phi\) outside a fixed large ball. Everywhere
\(L_q\phi\ge-C\). On the fixed ball,
\(\beta\phi+z\cdot\nabla\phi=(D/(1+|z|^2)-e)\phi\) has a strictly
positive margin once \(e\) is small. Choose \(A\) large there,
then shrink \(e>0\) further to absorb \((A/\sigma)e\phi\) in
the exterior positive contribution. Choose \(e<\sigma\).
This proves (3) retaining an actual positive margin.

An additional bound is needed for the possibly non-even conditional
correction:
\[
 \int\frac{(\phi(z+w)-\phi(z))^2}{\phi(z+w)+\phi(z)}\,d\nu(w)
                                                    \le C\phi(z).     \tag{4}
\]
On a fixed compact use the Lipschitz bound for \(\sqrt\phi\) to
integrate the inner squared difference and boundedness for the
tail. For \(R=|z|\) large use
\(|\nabla\sqrt\phi|\le C R^{-D/2-1}\) on the ball of radius \(R/2\)
about \(z\); this costs at most \(C R^{-D-\sigma}\).
The exterior integrand is at most \(\phi(z+w)+\phi(z)\).
Since \(\phi\in L^1\), the first outer integral is at most
\(C R^{-D}\int\phi\); the sending term costs \(C R^{-D-\sigma}\).
This proves (4).

## Original compensated flow plus the exact entropy correction

At fixed \(t,u,y,r\) set \(k(s)=t+u-s\),
\(Y_s=X_s+k(s)V_s-y\) for \(0\le s\le t\), and
\[
 R(s)^\sigma=r^\sigma+A\int_s^t k(l)^\sigma dl .
\]
Then \(dY_s=k(s)dV_s\). Along the original row the test
\(R(s)^{-\beta}\phi(Y_s/R(s))\) has drift at least
\(c_1 k(s)^\sigma R(s)^{-\beta-\sigma}\phi(Y_s/R(s))\)
by (3). All tests are on positive floors; there is no terminal
singular application of the stochastic change-of-variable formula.

For each color use CHB29's original-density martingale \(D_s\)
and its record likelihood \(Y^{\rm mark}(s,w)\), denoted \(b_s(w)\)
in this paragraph. On top of the original generator integrated
against \(Q_i\), the directed mark correction is
\(E_{P_i}\int D_{s-}q_s(w)(b_s(w)-1)R^{-\beta}(\phi'-\phi)d\nu\),
where \(\phi'=\phi((Y_{s-}+k(s)w)/R)\) and \(\phi=\phi(Y_{s-}/R)\).
With \(\Phi(b)=b\log b-b+1\), the elementary conditional Young
inequality of CHB29 gives for any \(\kappa>0\)
\[
 |(b-1)(\phi'-\phi)|
 \le \kappa\frac{(\phi'-\phi)^2}{\phi'+\phi}
                      +C_\kappa(\phi'+\phi)\Phi(b).
\]
Apply (4) after scaling \(w\) by \(k/R\), use \(q\le\Lambda\),
and choose \(\kappa\) so that the first term spends at most the
positive drift in (3). The negative remainder is now controlled
by the actual entropy mark measure
\(D_{s-}q_s(w)\Phi(b_s(w))\,P_i(d\omega)\nu(dw)ds\).
Its time marginal \(e_i(ds)\) has total mass at most \(\log(1/p_i)\)
by CHB29. The two spatial weights still refer to the same true
sender and receiver; positivity permits Tonelli. Integrating this
error in \(y\) over the whole space costs at most
\[
                  2C_\kappa\|\phi\|_1 R(s)^{d-\beta}e_i(ds).        \tag{5}
\]
Indeed both translated profiles integrate to \(R(s)^d\|\phi\|_1\)
for every fixed mark and history. This is where localization to the
actual density matters. Using a pointwise bound on the whole mark
entropy would instead introduce the exponent \(\beta\).

The initial conditioned distribution remains on the same fixed
compact. For \(t\in I, y\in K,0<u\le u_0,r\le1\), \(R(0)\) has
fixed positive lower and upper bounds and the normalized initial
forecast is in a fixed compact ball. Hence the expected initial
test is bounded below by one uniform \(c_2>0\) for each color,
even if its initial distribution was reweighted. At termination
the test equals \(r^{-\beta}\phi((F_{t,u}-y)/r)\).
For each \(t,y\) the lower bound is its positive initial value
minus a nonnegative error. The smaller of the two terminal bounds
is at least \(c_2\) minus the sum of both errors. Integrate in
\(t,y\), use (5), and observe with \(\tau=t-s\) that
\[
 R(s)\ge c\,\tau^{1/\sigma}(u+\tau).
\]
For fixed \(s\) the integral in \(t\) of \(R(s)^{-\gamma}\) is
therefore at most \(C L_\gamma(u)\). The measures \(e_i\) can be
taken outside this horizon integration because the path events
are fixed. Multiplication by \(r^{\beta-d}/\|\phi\|_1\) proves (1).

For genuine killing instead integrate the original test stopped
at the actual removal, then subtract the positive terminal test
at that true state from the stopped identity. This subtracts its
profile with weight \(R(\tau_{\rm kill})^{-\beta}\), whose spatial
integral costs \(R(\tau_{\rm kill})^{-\gamma}\|\phi\|_1\) per removal.
There is no non-even mark correction for the unconditioned killed
equation. The same \(t\)-integration proves the asserted variant;
remove time-zero mass only once. Localization to bounded marks,
states and increasing compact regions in these identities follows
from the original maximal bound, bounded positive-floor profiles,
(4), and (2) of CHB29.

## What the lag permits

Let \(b_\gamma=\gamma(1+1/\sigma)\). Splitting (2) at \(\tau=u\)
shows that as \(u\downarrow0\) the coefficient is bounded if
\(b_\gamma<1\), grows at most logarithmically if \(b_\gamma=1\),
and is \(O(1+u^{1-b_\gamma})\) if \(b_\gamma>1\).
If \(b_\gamma<1\), the proof also applies at \(u=0\), i.e. to the
actual positions, with a uniform finite coefficient. The strict
test in the given structural tuple supplies some \(\gamma<\sigma\);
a bound \(\gamma<\sigma/(1+\sigma)\) does not follow for all tuples.

At any fixed positive lag, sufficiently small removed mass or
path entropy preserves a positive \(c' r^\gamma\) overlap on the
stated time strip. In particular the two retained forecast supports
cannot be uniformly separated there by a fixed positive distance:
such separation gives an \(O(r^\sigma)\) upper bound by classifying
against the closer of the two supports and paying only the tail of
the normalized profile outside half that distance. This implication
concerns the actual marginal of the specified scalar-lag forecast
in \(d\) output dimensions. The native hard near-bit supports are in
full phase, and PFC29's specific event depends on its terminal
horizon. Neither independent-time transfer is automatic. The
full Hölder question is still open.

Dependencies: SFB29 v1 f59f3ef98ad76cebb2c74072f73eb5d89923dd6e,
CHB29 v1 9b98e47240abd426029b7097b24ac028823cd1d3, its augmented
review 27c300154318fce8a2e5c012e13bdcabb0a04b2e, and the original
FJR/FEF forecast conventions.
