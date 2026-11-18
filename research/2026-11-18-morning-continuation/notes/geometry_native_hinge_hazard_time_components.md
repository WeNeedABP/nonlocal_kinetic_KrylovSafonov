# The ordinary native hinge hazard has many short time components on actual paths

**CHZ29 v1, 18 November 2026.** Work in one spatial dimension with the native BSH28 or SBR28 sharp populations of MST29. Fix the compact transverse preparation, the interior strip \(I_*\), and the receiving velocity interval \(J'\) of MST29 `0aa5d0a42b20eeaff0d0aa3e517be3337a78e5d0`. Write \(a_i\) for the two deterministic disjoint receiving hinges in \([0,d_h]\) and \(\kappa\in(0,1)\) for WRC29's positive-age scalar position small-ball exponent on the surviving rows.

Choose a fixed compact sender box large enough for both prepared paths, with a positive interior margin. On \(I_*\) let the following genuine bounded coarse part of the physical bracket be observed along population \(i\):
\[
   D_i(t)=1_{\{\mathrm{live,\ sender\ in\ box}\}}
       \int_{J'} |a_i(t,X_t,u)-a_i(t,X_t,V_t)|^2\,du .
\]
The box and \(J'\) are fixed independently of the indices. One may also impose the prepared compact velocity interval on each sender using a slightly enlarged closed interval. There exist positive structural constants \(\gamma,p,C,c\) such that for every small sharpness \(\alpha\) and all sufficiently late classical indices \(j\), at least one of the two **original own-color path laws** assigns probability at least \(p\) to paths with both
\[
       |E_i|\le C\alpha,\qquad
       {\mathcal H}^\kappa_\infty(E_i)\ge c,\qquad
       E_i=\{t\in I_*:D_i(t)\ge\gamma\}.                          \tag{1}
\]
Here the content uses interval covers with cost the sum of their lengths to power \(\kappa\). In particular any cover of \(E_i\) by \(n\) intervals of total length at most \(A\alpha\), for fixed \(A\), must satisfy
\[
             n\ \ge\ c_A\alpha^{-\kappa/(1-\kappa)}.                \tag{2}
\]
Each such path has \(E_i\) meeting at least \(c' h^{-\kappa}\) mesh intervals at every mesh width \(0<h\le |I_*|\). In particular (2) applies to the number of connected components if it is finite. No deterministic exceptional-time set or receiver-colour averaging hypothesis is imposed.

## A conditional crossing-time measure on one fixed native history

Use the independent no-prior-tag survival laws \(\widehat P_0,\widehat P_1\) and their separate successful events \(G_i\) from TMS29 `ecceb7add5dd02d058671d56b78946f2503f1360`. On a successful pair there is a unique contact time \(S\) strictly inside \(I_*\), the two original positions coincide there, and the two velocity paths throughout the strip have magnitude at most a fixed \(M\). For a fixed successful path of population \(i\), integrate over the other surviving path and keep only its successful event. Push this subprobability to \(S\) and call it \(\nu_{\omega_i}\). Set it to zero when the fixed path is unsuccessful. The explicit time can be defined by the first zero after the common left endpoint, with a default off successful pairs; this gives a measurable kernel on the path spaces.

For every subinterval \(L\subset I_*\), with deterministic midpoint \(s\), the event \(S\in L\) implies
\[
                  |X^{1-i}_s-X^i_s|\le 2M|L|.
\]
For the fixed path the center is deterministic. The **other surviving law** is an actual positive lower stable law before the prepared horizon, and WRC29's positive-age bound is uniform in every center and midpoint on the strip. Therefore
\[
                  \nu_{\omega_i}(L)\le C|L|^\kappa.                 \tag{3}
\]
Intervals crossing an endpoint may be intersected with the strip. The argument works simultaneously for interval covers that depend arbitrarily on the fixed original path. By countable subadditivity, \(\nu_{\omega_i}(A)\le C{\mathcal H}^\kappa_\infty(A)\) for every Borel \(A\subset I_*\). Bounded densities, including the optional inverse transverse speed, would only change \(C\).

## Passage to the original one-path law

On \(G_0\times G_1\), outside a subevent of mass \(O(\alpha)+o_j(1)\), both original own sending hinges at \(S\) are \(\ge d_h-\eta\), with \(\eta=d_h/4\) fixed. This is MST29's original bounded joint stop and the bounded density of survival with respect to the independent native product. For each \(u\in J'\) at least one receiving hinge is zero, as both are evaluated at the same \(S,X_S\). Consequently \(D_0(S)+D_1(S)\ge |J'|(d_h-\eta)^2\). The fixed positive prepared pair mass thus gives, for a fixed \(\gamma>0\),
\[
       \sum_{i=0}^1\widehat E_i
           [\,\nu_{\omega_i}(\{D_i\ge\gamma\})\,]\ \ge c_1>0.
\]
Define \(m_i(\omega_i)=\nu_{\omega_i}(E_i)\), a bounded measurable functional by the explicit independent-path integral. Since \(d\widehat P_i/dP_i\le e^{\rho H}\), the sum of original \(P_i\)-expectations of \(m_i\) has a uniform positive lower bound. Hence at least one law gives \(m_i\ge c_2>0\) with probability \(\ge 2p\). By (3) every such path satisfies the content conclusion of (1). Using this measurable subevent also avoids any need to select a path-dependent optimal Hausdorff cover.

On live compact senders, the true landing density \(q\,|u-V_t|^{-1-\sigma}\) dominates a positive structural constant on all of \(J'\), up to the immaterial single velocity \(u=V_t\). Thus \(D_i(t)\le C\Gamma_{q_i}(a_i)(t,X_t,V_t)\) there. BSH28's ordinary full bracket budget gives \(E_i^{\rm native}|E_i|\le C\alpha+o_j(1)\), also for the SBR28 fixed selector after rebuilding the two populations. At fixed \(\alpha\) take \(j\) large, then use Markov's inequality with \(C\) large enough to lose less than \(p\) of probability. This proves (1). For an \(n\)-interval cover of lengths \(\ell_k\), concavity gives \(\sum_k\ell_k^\kappa\le n^{1-\kappa}(\sum_k\ell_k)^\kappa\), proving (2). The mesh statement follows directly from the same content lower bound.

In particular a uniform deterministic bound on the number of high-hazard components with growth \(o(\alpha^{-\kappa/(1-\kappa)})\), even just outside exceptional sets of native probability tending to zero, would exclude the sharp scenario. The exact equation currently supplies only the small expected ordinary duration, while (1) shows how broadly that duration must be distributed in the native path time.