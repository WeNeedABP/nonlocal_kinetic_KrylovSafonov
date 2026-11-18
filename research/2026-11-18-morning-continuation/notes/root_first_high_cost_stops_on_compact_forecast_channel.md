# First high-future-cost records must charge the actual compact forecast channel

**DGF29 v1, 18 November 2026.** The lower and upper comparisons below
use the *same* compact original senders, the *same* top-hat observation,
and the *same* time horizon. The result is a necessary weighted bound on
the law of the first actual cost-threshold crossing. The available bound
on its unweighted probability does not contradict this necessity.

## Compact-path lower bound after a stopping time

Use the two ordinary original laws and bounded starts of SFB29/FEF29.
Fix an elapsed-time strip \(0<a_0\le t\le b_0\), a bounded output cube
\(K\) with positive volume, and any deterministic measurable lag
\(0\le u(t)\le u_0\). The time origin may be shifted. There is a common
compact prehistory gate \(G_{t-}\) and a structural
\(0<\gamma<\sigma\) such that the following holds for any two stopping
times \(\tau_i\) of the true paths, including infinity. Write
\(\nu_i(ds)=P_i(\tau_i\in ds)\) on the finite time interval, and for the
alive prehistory distribution of \(F_t=X_t+u(t)V_t\) put
\[
 \mu^i_t(B)=P_i(F_t\in B,\,G_{t-},\,\tau_i>t).
\]
For every measurable \(I\subset[a_0,b_0]\) and all sufficiently small
\(r>0\),
\[
 r^{-d}\int_I\int_K\min_i\mu^i_t(B_r(y))\,dy\,dt
 \ \ge\ r^\gamma\left\{c|I|-C\sum_i\int W_{I,u}(s)\,\nu_i(ds)\right\},
                                                                    \tag{1}
\]
where
\[
 W_{I,u}(s)=\int_{I\cap(s,\infty)}
       (t-s)^{-\gamma/\sigma}(u(t)+t-s)^{-\gamma}\,dt .             \tag{2}
\]
One may keep the finite-\(r\) cutoff in the cost, using instead the
integrand \(C\min\{r^{-\gamma},
(t-s)^{-\gamma/\sigma}(u(t)+t-s)^{-\gamma}\}\).
Constants in (1) depend only on the fixed compacts, strip and tuple.
They are uniform in the stopping rule, measurable lag, substrip and
radius. In particular there is no charge for the fraction of paths
outside the structural gate.

Here are the details needed to apply the compact proof in the presence
of genuine removal. For each fixed \(t,u=u(t)\), set
\(R_s^\sigma=A\int_s^t(t+u-l)^\sigma dl\), \(Z_s=X_s+(t+u-s)V_s\),
and \(\beta=d+\gamma\) with SFB29's compact-path exponent. Use its
nonnegative compact test \(0\le\phi\le1\). Write \(s_0=t/2\),
\(s_n=t-(t/2)2^{-n}\), \(R_n=R_{s_n}\),
\(D_n(y)=R_n^{-\beta}\phi((Z_{s_n}-y)/R_n)\).
With the genuine velocity-excursion events \(H_*\) on \([0,s_0]\)
and \(H_n\) on \([s_n,s_{n+1}]\), FEF29 §1 and SFB29 (7) give
\[
 E[1_{H_*}D_0(y)]\ge c,\qquad
 E[1_{H_n}D_{n+1}(y)\mid{\cal F}_{s_n}]\ge D_n(y).                 \tag{3}
\]
The first estimate is uniform in \(y\in K,t,u\). The ratios
\(R_{n+1}/R_n\) stay in \([2^{-1-1/\sigma},2^{-1/\sigma}]\).
Choose the first \(N\) for which \(C_*R_N\le r/2\), with \(C_*\)
large enough for both the compact test support and the terminal flight
bound in FEF29. Uniformly for small \(r\), \(R_N\asymp r\).
On the last leg the genuine maximal event \(H_f\) has conditional
probability at least \(3/4\); on \(H_f\) and \(D_N(y)>0\) we have
\(|Z_t-y|<r\). Whenever all velocity events hold the whole path up to
\(t\) stays in the same fixed compact, independently of \(t,r,u,y\).
This follows by summing the geometric velocity excursions; choose the
predictable gate with a strictly larger compact if necessary. A pure
jump with the specified compensator has no atom at a deterministic time.

Multiply the \(n\)-th step by the indicator of its successful prior
velocity events and \(\tau_i>s_n\), then subtract the tests on
\(s_n<\tau_i\le s_{n+1}\). Discard the other indicators only in these
nonnegative debits. This charges
\(E[1_{\{s_n<\tau_i\le s_{n+1}\}}D_{n+1}(y)]\).
The preparatory error is
\(E[1_{\{\tau_i\le s_0\}}D_0(y)]\).
The last leg retains the factor \(3/4\) in the positive term and
charges \(E[1_{\{s_N<\tau_i\le t\}}D_N(y)]\). These follow by the
conditional probability bound before subtracting the new removals.
In particular no conditional future row is used. The resulting lower
bound for \(C r^{-\beta}\mu^i_t(B_r(y))\) is a structural positive
constant minus this sum of positive losses with bounded factors.

For each actual history, \(\int D_n(y)dy=\|\phi\|_1 R_n^{-\gamma}\).
On an ordinary leg the charged radius is comparable to \(R_s\) at
every removal time \(s\) in that leg. On the first half \(R_{s_0}\)
is likewise comparable to \(R_s\); on the last leg the charge is at
most \(C\min\{r^{-\gamma},R_s^{-\gamma}\}\). This minimum also
bounds the earlier charges up to constants. At \(s=t\) interpret the
second entry as infinity. Since
\(R_s\asymp (t-s)^{1/\sigma}(u+t-s)\), taking the smaller of the
two terminal bounds and integrating first in \(y\), then in \(t\),
proves (1) and its cutoff version. The diagonal \(s=t\) has zero
product measure \(dt\,\nu_i(ds)\), even if the stopping measure has
atoms. No lower bound for a Student-smoothed overlap is converted
into a ball estimate.

## Consequence for exactly the low-cost senders of JOC29

Fix one actual MCF horizon \(T\), prefix \(M\), and a positive-length
interval \(I\) strictly within the eligible JOC29 band, with
\(u(t)=T-t\) bounded below on \(I\). Use the compact just constructed,
enlarged to include the true postvelocities for marks of size at most
one. Let \(L(t)>0\) be JOC29 (2) for this compact. Fix
\(0<K_0<\inf_I L/4\). Write, for the original color,
\[
 N^i_t=E_i[A^i_{t_f}\mid{\cal F}_t],\qquad
 U^i_t=N^i_t-A^i_t,\qquad
 \tau_i=\inf\{s\le t_f:N^i_s>K_0\}
\]
with value infinity if the set is empty and using the càdlàg martingale
version. This is a stopping time in the usual filtration. At ordinary
times on \(\{\tau_i>t\}\), \(U^i_{t-}\le N^i_{t-}\le K_0\), since
\(A^i\) is nonnegative. Thus the alive compact sender law is a
submeasure of JOC29's cheap compact sender law. The compact comes from
the original actual paths. This argument changes neither the postmark
potential nor its physical bracket.

Use a common fixed \(r_0\le\inf_I u\) and dyadic radii \(r_j=2^{-j}r_0\).
By JOC29 (3), \(r_j^{-\sigma}\int_I B_c(t,r_j)dt\to0\).
Combining this fact with (1), \(\gamma<\sigma\), gives the necessary
lower bound
\[
 \sum_i\int (T-s)^{-\gamma}
       \int_{I\cap(s,\infty)}(t-s)^{-\gamma/\sigma}\,dt\,
                          P_i(\tau_i\in ds)\ \ge c'|I|.             \tag{4}
\]
This identity of the weight uses \(u(t)+t-s=T-s\). The assertion
concerns one specified finite horizon with its own actual martingales.
It makes no claim that the stops for two different horizons coincide.

In particular, if \(I=[T-2h,T-h]\) lies in the fixed strip and JOC
range, and \(K_0\) satisfies the requirement above, the weight in (4)
is at most \(C h^{1-\gamma(1+1/\sigma)}\). Indeed \(T-s\ge h\) and
integration of \((t-s)^{-\gamma/\sigma}\) over any such interval
is at most \(C h^{1-\gamma/\sigma}\). Therefore
\[
 \sum_iP_i(\tau_i\le T-h)\ge c h^{\gamma(1+1/\sigma)},\qquad
 \sum_i E_i A^i_{t_f}\ge c K_0 h^{\gamma(1+1/\sigma)} .             \tag{5}
\]
For the second assertion use the nonnegative martingale maximal
inequality. The distinction between strict crossing and a first
approach to the threshold at the endpoint does not increase its
probability past the weak maximal bound, by a level approximation.
The first inequality can be restricted further in time using its
unweakened weighted form (4).

This is a constraint on actual *first* high-cost excursions, beyond the
earlier observation that an arbitrary ungated marginal can supply the
missing mass. It is compatible with a uniformly bounded original mean
cost: the allowed \(K_0\) is at most logarithmic in \(1/h\) on these
bands, while the right side of (5) includes a positive power of \(h\).
For a full contradiction one must exclude (4) on a suitable band, or
use information beyond this first moment about the actual stopping
measures. No unrestricted Hölder theorem or counterexample follows.

Sources: SFB29 f59f3ef98ad76cebb2c74072f73eb5d89923dd6e; FEF29
b195755a5ba85d219d70d19528dd701c0a9de40b; JOC29
b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab. All native domain and
order-of-limit qualifications of those results apply.
