# A pathwise focal exclusion and a finite-cost conditioned spatial experiment

**PFC29 v1, 18 November 2026.** Use the original MCF conditional
laws and PCL level separation. This strengthens the expected future
cost to an exponentially unlikely joint event for two compact
receivers. It also gives an actual fine spatial observation for
laws conditioned on a bounded total cost. No new Markov family is
selected.

Fix a horizon \(T\), finite logarithmic prefix \(M\), and
\(u=T-t=\tau_*e^{-z}\) in MCF's valid range. Denote its nonnegative
additive costs by \(A^i\), as in JOC29. Use PCL1 with
\(d_v\ge c_d e^{-c_{\rm sep}v}\), \(0<c_{\rm sep}<1\), and its
factor-three separation of opposite good sets at the same physical
time. The coefficient of the bad-level indicator in MCF1 is at
least \(m_->0\). All inequalities below concern the same original
classical approximation, row, two conditional colors and horizon.
They also apply to specified strong Markov receivers for that row.
Fix a common compact velocity bound \(B\) at the receiving time.

Choose \(1<b<1/c_{\rm sep}\), put
\(\ell=\min\{(b-1)z,M-z\}\), and set
\(\rho_z=c_d e^{-c_{\rm sep} b z}/8\). For two states at time \(t\)
with \(|v_i|\le B\) and \(|F_0-F_1|\le2\rho_z\),
where \(F_i=x_i+u v_i\), continue their two original futures
conditionally independently. There are structural \(c>0,C<\infty\),
also depending on the compacts and fixed parameters, such that
at sufficiently large \(z\),
\[
 {\mathbb P}\!\left\{
   (A^0_{t_f}-A^0_t)+(A^1_{t_f}-A^1_t)<c\ell
           \ \middle|\ \text{the two actual histories}\right\}
      \le C e^{-z}.                                                   \tag{1}
\]
If native fields are valid in growing boxes, include the fixed
spatial compact of the senders and all paths used in the good event
in those boxes, before the indicated classical limit.

To prove (1), let \(G\) require both velocity paths to move by at
most one between \(t\) and \(t_f=T-\tau_*e^{-M}\). Splitting true
marks at a fixed radius and using the compensated inner squared
maximal estimate as in PCL5 gives
\({\mathbb P}(G^c)\le C(T-t)\le C e^{-z}\). At each future time
\(s\) on the logarithmic band \([z,z+\ell]\), kinetic flight gives
\[
 X_s^i=F_i-(T-s)v_i+\int_t^s(V_r^i-v_i)\,dr .
\]
On \(G\) the two positions differ by at most
\(2\rho_z+2(B+1)\tau_*e^{-z}<3d_{\log(\tau_* /(T-s))}\).
Here the strict exponent condition \(c_{\rm sep} b<1\) is essential.
The two raw spatial bad-level indicators cannot both vanish. The
Student ground on \(B_{B+1}\) is bounded below. Thus the sum of the
two true grounded running costs is at least a fixed positive
constant at every time of this logarithmic band. Integrating
\(ds/(T-s)\) gives \(c\ell\). The displacement summands of MCF1
are nonnegative throughout, including on the exceptional paths.
This proves (1) without sampling a reference mark. The compact
velocity assumption and the shorter exponent range are the price
for this pathwise estimate.

Fix a budget \(K>0\) independently of \(t\), and write
\(C_i=\{A^i_{t_f}\le K\}\) and
\(D_i(t)={\mathbb P}_i(C_i\mid{\cal F}_t)\). Use their bounded
martingale versions. At every eligible pair of histories above with
\(2K<c\ell\), independence of the two complete genuine continuations
and (1) imply
\[
                         D_0(t) D_1(t)\le C e^{-z}.                  \tag{2}
\]
The past costs are nonnegative. The conditional calculation is
valid using the native future kernels, including any original
birth tags and the already accumulated costs. It also holds for
the disintegrated ordinary histories almost everywhere. At a
marked receiving time the conditioning includes the actual poststate.

Let \(\mu_i\) be the compact-gated ordinary forecast marginal at
this time, and \(\eta_i\) the same submeasure with additional
weight \(D_i(t)\). This is exactly the unnormalized original
path law restricted to \(C_i\), observed at this time and gate,
by conditional expectation. For every \(0<r\le\rho_z\), set
\(P_i(y)=\mu_i(B_r(y))/|B_r|\),
\(Q_i(y)=\eta_i(B_r(y))/|B_r|\). Integrating (2) against the
product of the two ordinary input restrictions to \(B_r(y)\) gives
\(Q_0(y)Q_1(y)\le C e^{-z} P_0(y)P_1(y)\) for almost every \(y\).
Cauchy--Schwarz and the subprobability masses now give
\[
                 \int\sqrt{Q_0Q_1}\,dy\le C e^{-z/2}.               \tag{3}
\]
Both the particular event and the particular blur in (3) are
specified. This is stronger than a Markov bound on the mean running
cost for the fine face of this conditioned experiment.

MCF6 bounds the horizon integral of \(\sum_i {\mathbb E}_i A^i_{t_f}\)
uniformly after the prescribed limits. On horizons with this sum
bounded by \(L\), \(p_i={\mathbb P}_i(C_i)\ge1-L/K\). Such horizons
occupy all but measure \(C/L\) of the fixed interval. For \(K>2L\),
the normalized conditioned path law has relative entropy exactly
\(-\log p_i\le2L/K\) with respect to its original law. This follows
directly from its density \(1_{C_i}/p_i\). The factor \(1/p_i\)
in the normalized version of (3) is then harmless. Conditioning on
the complete prefix can alter the predictable drift and both signed
velocity jump rates. In particular, the original even-row SFB29
lower bound cannot be applied to the conditioned laws solely from
this entropy estimate. Here the conditioning also depends on \(T\).
An entropy transfer for the exact distributions in (3), or a
same-law spatial lower bound for their compact-gated forecasts,
would be additional work.

Dependencies: MCF v1 6089f1d8d659daccad4dc4132495015b6910bfac;
PCL v1 220cbeaefadbd7f3d512ba72298355b5877ae06d; JOC29 v1
b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab. The full target is open.
