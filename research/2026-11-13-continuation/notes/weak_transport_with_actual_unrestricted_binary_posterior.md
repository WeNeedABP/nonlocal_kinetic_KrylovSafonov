# Weak transport tested by the actual unrestricted binary posterior

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: HWT-D, version 1.
Status: proved auxiliary fixed-floor extension, subject to its cited new
source/UI inputs; independent audit requested. No covariance sign is claimed.

Exact inputs:
- HWT v1 e0c75d92c3274517b99dfc30d701f093e1a222b4, root audit
  988b80d2c5a60ce4ae8b4a8cbb273a663eeedc30;
- HRP v1 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71;
- PRC-L v2 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049;
- PRC-T v1 8c83514a9b0a49704523815c7dbedebbd58db243;
- BUI v1 bd07ccdd709b262bd5ed291d092da4fb573a9204;
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.

PRC-T's physical time-score proof applies to the physical component
even while the original source is active. BUI pays precisely its
additional birth-output component. This permits a particular
time-active HWT test: the actual unrestricted IMMUTABLE-BIT posterior.
It does not authorize arbitrary time-active selectors or uniform
vanishing-observation-floor limits.

## 1. Full-time score uniform integrability at the fixed floor

Fix epsilon>0, a bounded physical/horizon domain, and all the actual
original first-source conventions. Let u(T,t,O)=P_N(I=1|O) be
PRC-L's unrestricted binary posterior. For any 0<=E<=1 with
int pE<=d, PRC-T applied to the physical part gives, for R>=1,
\[
 \int pE|(\partial_tu)_{\rm phys}|
       \le C_{\epsilon,R}d^{1/2}+CR^{-\sigma}.
\]
BUI gives for the literal birth part
\[
 \int pE|(\partial_tu)_{\rm birth}|
       \le C\delta+\omega(K)+C_{\epsilon,K,\delta}d .
\]
Both integrations include the same actual time/horizon variables.
Consequently
\[
 \boxed{\quad
 \int pE|\partial_tu|\longrightarrow0
       \quad\hbox{whenever }d\longrightarrow0,
 \quad}                                                  \tag{HWD1}
\]
uniformly in the native family with epsilon fixed. The order is:
native limit first with R,K,delta fixed, then R,K to infinity and
delta to zero. This is uniform integrability, not a full time-Lp
bound.

## 2. The exact time-active natural test

Keep HWT's SAME natural U and spatial literal receiver average
bar U, and put e_r=U^r-bar U^r. Its actual value, source and full
jump-energy budgets are the ones in HWT1--2.

For each artificial T and fixed auxiliary samples define
\[
 G=g(v)h(x+(T-t)v+\epsilon Z),\quad
 \widehat u(t,x,v)=u(T,t,x+(T-t)v+\epsilon Z,v-Y).
\]
Use the exact adapted natural-law weight
\[
 H_t={a_S\over b_0}e^{A_t}{G\widehat u\over s(V_t)},
 \qquad A_t=\int_S^t{\cal V}_S,\quad s=g_S.             \tag{HWD2}
\]
The actual path likelihood, including A_t, is unchanged.
Transport cancels on the observation arguments, so the new drift
term relative to HWT's fixed test is exactly
\[
 {a_S\over b_0}e^{A_t}{G\over s}\,
                  \partial_tu(T,t,O),                 \tag{HWD3}
\]
where the derivative is at FIXED O.

The original/natural change of law identifies its e_1 pairing as
\[
 \left|\int E^S e_1\,({\rm HWD3})\right|
 \le\int p\,E_N[|U-\bar U|\mid O]\,|\partial_tu| .
                                                               \tag{HWD4}
\]
The conditional error belongs to [0,1] and has total integral
O(d_j) by HRP. Thus HWD1 makes HWD4 tend to zero.
No source posterior is substituted for the actual u.

## 3. The remaining drift and bracket terms have uniform fixed-floor bounds

The test H is uniformly bounded because 0<=u<=1,
|A_t|<=C and g/s is bounded.

For the small original physical drift, write
\[
 G^{-1}L_q^{sm}(G\widehat u)
       =L_{Q_G}^{sm}\widehat u+u{\cal V}_{G,sm}.
\]
PRC-L gives its first term in L2 of the actual observation measure
with constant C_epsilon. The ground potential is structurally
bounded. After the exact likelihood conversion, its product with
e_r is O(C_epsilon sqrt(d_j)).

For the COMPLETE original large drift, use boundedness of u and
\[
 \int_{|w|>1}q(v,w)G(v+w)\nu(dw)
 \le C\int_{|w|>1}q(v,w)s(v+w)\nu(dw)
 \le C s(v).                                           \tag{HWD5}
\]
The outgoing part is bounded by C G(v). Its e_r pairing is
therefore O(d_j) by the ordinary s-weighted HRP fidelity.
This step uses no large Gaussian likelihood moment.

For completeness, the predictable natural bracket of H also has
a uniform integrated bound C_epsilon. Set eta=G/s. At small marks
the ratio eta(v+w)/eta(v) is bounded and differs from one by O(|w|).
Split
\[
 \Delta(\eta\widehat u)
       =\eta\,\Delta\widehat u
                   +(\Delta\eta)\widehat u(v+w).
\]
After multiplying by the exact natural weight, its first squared
term is bounded by C G(v)|Delta u|^2, and its second by
C G(v)|w|^2. PRC-L's small-translation L2 bound integrates both
against the full stable small measure.

At large marks use
\[
 s(v+w)|\eta(v+w)u(v+w)-\eta(v)u(v)|^2
 \le 2{G(v+w)^2\over s(v+w)}
           +2s(v+w){G(v)^2\over s(v)^2}.
\]
The first term is at most C s(v+w), and the second integrates
by the same complete Student convolution bound as HWD5.
The bounded exponential A_t creates no new jump. Hence
\[
 \int E^S\Gamma(H)\le C_\epsilon.                       \tag{HWD6}
\]
Cauchy--Schwarz with the native full Gamma(U) budget gives the
cross-bracket bound C_epsilon sqrt(d_j). All actual receivers
and the natural small drift remain present.

## 4. Legality and endpoints

At each fixed classical stage, PRC-L's density identities and
differentiated observation kernels give local absolute continuity
in time and smoothness in O. On a fixed output compact and on
times m(t)>=delta, BUI's positive density lower bound makes u
locally absolutely continuous in time with the required spatial
derivatives. Time smoothing and ordinary output localization
therefore justify the product formula there.

The omitted initial portion has cumulative population mass at
most delta; its artificial initial potential is at most C delta.
Let delta decrease to zero at the fixed stage. The bulk passages
are justified by HWD1 and the drift/bracket bounds above; the
bounded actual source and zero initial population remain unchanged.
No altered physical law or source restriction is introduced by
this proof localization.

The true source term in HWT's product rule is O(d_j), since H is
bounded and HRP supplies the aggregate product-receiver error.
For a fixed fine floor tau_f, integrating T pays the fine endpoint
potential exactly as HWT10:
\[
 \int_T|E^S[e_r(T-\tau_f)H_{T-\tau_f}]|dT
       \le C\int_t E^S|e_r(t)|dt\le C d_j.
\]
This uses the SAME population and U for every T. The initial
zero-population potential is zero. No new instantaneous fidelity
or time-variation estimate is claimed.

## 5. Result and its limit

Apply the preceding product identity to r=1 with the test G u.
Apply the original fixed-test HWT identity to r=2 with test G.
For the same source-to-fine intervals and horizon convention,
\[
 \boxed{\quad
 \left|\int_T\int
    E_N[T(\bar U^2)-2u(T,t,O)\,T\bar U]\,dt\,dT\right|
       \longrightarrow0
       \quad\hbox{as }d_j\longrightarrow0
       \hbox{ at fixed epsilon and fixed floor}.
 \quad}                                                  \tag{HWD7}
\]
Thus the explicit spatial-label transport term is paid for this
actual unrestricted BINARY posterior, including its active source
times. A finite dictionary or frozen endpoint selection is no
longer needed for this particular test.

The estimate is signed. It gives neither the total variation of
T bar U nor the time-variation norm needed by OST. Its constants
and the order in HWD1 are not uniform as epsilon vanishes.

Most importantly, the original physical generator still acts on
the observation predictor with its hidden parent-dependent row.
Replacing the label by bar U does not remove that conditional
coefficient covariance. HWD7 supplies no sign or closing estimate
for PRC's covariance, equivalently the HRP spatial residual
quadratic form. The full target remains unresolved.
