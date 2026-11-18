# A single stationary scalar row has a spatial density outside finite critical Lorentz classes at every buffered time

**HRE29 v1, 18 November 2026.** In \(d=1\), for every \(\sigma\) sufficiently close to \(2\) from below, take the one fixed high-contrast autonomous even scalar row of the earlier HPH1–7 construction `5fea664cee729cfc131301766d3d7c718d3d3969`. Use its strict Lyapunov degree \(0<e<\min(1/2,\sigma/2)\). There is a deterministic phase \(z_*\ne0\), a fixed buffered strip \([1/2,3/4]\), and \(c,C,r_0>0\) such that the **standard original physical cutoff laws**, with coefficient equal to the common lower bound on \(|w|<\delta\), satisfy
\[
 \inf_{1/2\le T\le3/4}
 P^\delta_{z_*}\{|V_T|\le Cr,\ |X_T|\le Cr^{1+\sigma}\}
            \ \ge\ c r^{\sigma-e},
        \qquad C\delta\le r\le r_0 .                                \tag{1}
\]
All comparabilities here are at one fixed strictly positive ellipticity tuple; \(c,C,r_0\) may depend on it. A subsequential limit from this **same deterministic start** is an actual law of the same autonomous row and satisfies (1) at all \(0<r\le r_0\) and all \(T\) in that strip simultaneously.

This row has one affine argument \(x\), so VPK29 `39c7db3148d59a5ed34d993fd2bb32e7fcd4acf1` guarantees that these genuine terminal positions have a spatial density \(p_T\), uniformly in a weak \(L^l\) for some \(l>1\). Nevertheless, for
\[
          p_*=\frac{1+\sigma}{1+e}<1+\sigma ,
\]
the limiting density fails to lie locally in \(L^{p_*,q}(dx)\) for every \(1\le q<\infty\) at **every** \(T\in[1/2,3/4]\). The canonical cutoff density has \(\|p_T^\delta\|_{L^{p_*,q}(-1,1)}\ge c_q [\log(1/\delta)]^{1/q}\) for small \(\delta\), uniformly in these \(T\). In particular no uniform terminal spatial power above \((\sigma-e)/(1+\sigma)\) is possible even for this one-affine class. The construction uses repeated ordinary visits, autonomy, and an actual initial transition minorant. A positive-probability hit at a random time alone would not give (1).

## Uniform annular return bounds for the standard cutoff

Write \(S(x,v)=|v|+[(1+\sigma)|x|]^{1/(1+\sigma)}\) and \(U\) for HPH10's positive continuous homogeneous barrier. HPH11 gives \(c S^e\le U\le C S^e\) and
\[
      (v\partial_x+L_q)U\le -c S^{e-\sigma}\quad (x\ne0).
\]
Its velocity Hessian is continuous on compact phase annuli, including \(x=0,v\ne0\), by HPH5. Homogeneity gives \(|\partial_v^2 U|\le C S^{e-2}\) everywhere off the joint origin. At \(S\ge r\) and \(\delta\le r/4\), the change to the true standard lower-constant multiplier on \(|w|<\delta\) has paired-generator cost at most
\[
          C\delta^{2-\sigma}S^{e-2}
           \le C(\delta/r)^{2-\sigma}S^{e-\sigma}.
\]
Thus for \(\delta\le c_0r\) the negative source keeps at least half its size. The HPH6 stopped Itô passage applies on any fixed annulus \(r<S<R\) for each \(\delta\): the physical time occupation of \(x=0\) is zero by the true finite-cutoff full-phase density, and compensation excludes any jump at \(x=0\). The zeros there have transverse nonzero velocity on a compact annulus. HPH6's space mollification, locally integrable spatial derivative at each transverse passage, and bounded velocity derivatives give the stopped identity. This uses no difference estimate across the joint origin. In the rare case of a zero at the left limit of an exit, absence of a simultaneous jump at \(x=0\) and the annular localization give the same transverse conclusion.

For \(\tau\) the first entrance into \(S\le r\) or \(S\ge R\), optional stopping as in HPH12 therefore gives, for every \(r<S(z)<R\),
\[
   E_z^\delta\tau\le C R^{\sigma-e} S(z)^e,\qquad
   P_z^\delta(\text{upper exit})\le C R^{-e}S(z)^e.                 \tag{2}
\]
These constants are independent of \(r,R,\delta\) in the indicated range. Starting in \(S\le r\) or \(S\ge R\) uses its actual state without projecting any exit.

## A sequence of visits in a fixed available duration

Fix any positive duration \(L_0\) small enough for the later strip. Choose \(R>0\) with \(R^\sigma\ll L_0\), and a fixed open phase box \(K\) with \(0<S(z)\le bR\) on its closure, \(b>0\) sufficiently small and \(\inf_K S>0\). By (2), uniformly over starts in \(K\) and small \(r\), the original process reaches \(S\le r\) without upper exit, before \(L_0/4\), with probability at least \(3/4\). Use the two bounds of (2) and Markov's inequality, reducing \(b,R\) as required.

From any visit in \(S\le r\), run for the deterministic holding time \(d_r=c_1r^\sigma\). The true conditional maximal bound for velocity gives
\[
 E\sup_{t\le d_r}S(X_t,V_t)^e\le C r^e,\qquad
 E\int_0^{d_r}1_{\{S(X_t,V_t)\le C_1r\}}dt\ge d_r/2 .             \tag{3}
\]
For the first bound integrate the tail \(\min(1,Cd_r a^{-\sigma})\) of the velocity increment. For position use \(\sup|X_t-X_0|\le d_r(|V_0|+\sup|V_t-V_0|)\), and the smaller velocity moment \(e/(1+\sigma)\). For the second, require \(\sup|V_t-V_0|\le r\), of probability \(\ge1/2\) for the fixed small \(c_1\).

At the end of the holding interval, declare failure if \(S\ge R\). If \(r<S<R\), run to the next boundary as in (2), declaring failure only at an upper exit. If \(S\le r\), that time is already the next visit. Given the original visit, the failure probability is at most \(C(r/R)^e\) by (2)–(3). The conditional expected elapsed duration through termination or the next visit is at most \(d_r+C R^{\sigma-e}r^e\). These are bounds for the entire actual trajectory, including jumps out of the holding ball.

Attempt \(n=\lfloor\epsilon (R/r)^e\rfloor\) cycles, with a small fixed \(\epsilon>0\), freezing the bookkeeping after a failure. For every \(k\le n\), conditional on a successful first small visit, the chance of prior failure is \(\le C\epsilon\). The expected elapsed sum up to termination or the start of that cycle is \(\le C n(d_r+R^{\sigma-e}r^e)\le C'\epsilon R^\sigma\). Choose \(\epsilon\) small. With probability bounded below the \(k\)th visit starts before \(3L_0/4\) without failure, including the initial entrance. The following holding interval fits before \(L_0\); apply the conditional second estimate of (3) at that visit. The accounted holding intervals are disjoint. For all sufficiently small \(r\), uniformly over the original \(K\) starts,
\[
    E_z^\delta\int_0^{L_0}1_{\{S(X_t,V_t)\le C_1r\}}dt
                      \ge c n d_r\ge c_{L_0} r^{\sigma-e}.           \tag{4}
\]
This is the gain over a single random visit, which would yield only \(r^\sigma\).

## One initial minorant over a nonzero interval of physical times

Choose \(z_*=(1,1)\). The scalar HPH amplitude is identically one at positive angular ratios, or one may choose a larger positive ratio beyond its fixed compact transition region. On a fixed open phase neighborhood of a short drift flight from this start the coefficient is therefore the constant upper multiplier in the HPH normalization, and its standard physical cutoff is a deterministic additive velocity row (possibly with a different small-mark constant). There exist a fixed small time interval \(J=[s_1,s_2]\subset(0,1/4)\), an open phase box \(U_*\) with compact closure in this constant region, and a constant \(c_*>0\), all independent of small \(\delta\), such that
\[
                         P^\delta_s(z_*,dz)\ge c_*1_{U_*}(z)\,dz,
                                \qquad s\in J .                     \tag{5}
\]

Here is a construction preserving support and the true endpoint density. In the global homogeneous surrogate choose two small, nonzero opposite velocity marks near \(w_0,-w_0\) at two separated times near \(s_0/3,\,2s_0/3\), where \(s_0\in(0,1/4)\). All nearby controlled paths through times \(s\) close to \(s_0\) stay strictly in the constant region. For fixed \(s,t_1,t_2\) and remaining path, the terminal phase is affine in the two chosen real marks, with columns \((s-t_1,1),(s-t_2,1)\) and absolute determinant \(t_2-t_1\). Choose fixed mark intervals about the two prescribed marks; these linear images contain an open box with margin at the central parameters. Next choose \(J\) and the two time intervals sufficiently small that a common smaller box \(U_*\) remains in every image even after a sufficiently small perturbation of both terminal coordinates. Restrict the additive Poisson jumps above a small \(\epsilon_0>0\) to exactly one in each prescribed time/mark interval and no others through the latest time in \(J\). Their joint time/mark densities have uniform positive lower bounds on those intervals because both bounds of the original homogeneous row are structural. The independent sum of the remaining compensated jumps has expected squared supremum \(\le C\epsilon_0^{2-\sigma}\), uniformly in \(\delta\). Taking \(\epsilon_0\) small gives probability at least half that its whole velocity and spatial perturbations preserve all margins. Changing variables in the two actual marks, then integrating the separated times and independent remainder, proves (5). All selected paths are in the original constant region, so the identical physical drivers give an actual sublaw of the unmodified row there.

Set \(L_0=s_2-s_1>0\) in (4). For every \(z\in U_*\) and \(T\in[1/2,3/4]\), the deterministic duration \(T-s_2\) lies in one fixed positive compact interval. The original open-box steering estimate CB2 sends a uniform positive mass into \(K\) at that time, from every \(z\in U_*\), using only the structural bounds of the physical cutoff row. There is no spatial or velocity killing in this steering; a fixed sufficiently large compact contains the piecewise constant controls. Restart in \(K\) and apply (4), obtaining
\[
     \int_{T-s_2}^{T-s_1}P^\delta_z(S(X_t,V_t)\le C_1r)\,dt
                              \ge c\,r^{\sigma-e}.                  \tag{6}
\]
For **the same fixed** endpoint \(T\), autonomy and (5) imply for each \(s\in J\) that
\[
 P^\delta_{z_*}(S(X_T,V_T)\le C_1r)
       \ge c_*\int_{U_*}P^\delta_z(S(X_{T-s},V_{T-s})\le C_1r)\,dz.
\]
Integrate over \(s\in J\) and use (6). This proves (1) from the one fixed source, at each prescribed time on the strip.

## An actual limiting law and the Lorentz endpoint

The standard cutoff laws have tight velocity paths by compact containment and the conditional maximal increment bound at stopping times. The position integrals are continuous and tight jointly. On any converging subsequence the limiting paths have no deterministic jump times by the same uniform increment bound, so joint evaluation converges at every fixed \(T\). For each compact positive time interval the limit has zero ordinary time at \(v=0\). Indeed WRC29 bounds the original probability in every open velocity interval \((-b,b)\) there by \(C b^\kappa\); integrate in time, pass by Fatou at a.e. path-continuity time in a Skorokhod representation, and let \(b\downarrow0\). Exhaust positive time by compact intervals. The original scalar amplitude is continuous off the joint origin. For smooth bounded compact tests the cutoff generator differs from the full generator with that amplitude by \(O(\delta^{2-\sigma})\) uniformly and is bounded. Therefore the approximate martingale problems pass under bounded convergence at a.e. time, with transport handled by compact support (or ordinary localization). The limiting process solves the original kinetic martingale problem with its actual even stable scalar row and \(X'=V\). The proof needs no uniqueness at the origin and never chooses a continuation by conditioning on a null event.

Weak convergence at each fixed \(T\) and closed-ball upper semicontinuity transfer the lower bound for \(S\le C_1r\) to the limit. VPK29's spatial upper bound passes by testing open spatial sets and outer regularity, so the true limiting spatial density exists at each such \(T\).

Put \(\gamma=(\sigma-e)/(1+\sigma)=1-1/p_*\). Formula (1) yields \(\int_{|x|\le b}p_T^\delta(x)dx\ge c b^\gamma\) for all \(C'\delta^{1+\sigma}\le b\le b_0\), with a fixed small \(b_0<1\). Test against the nonnegative function
\[
  1_{\{|x|\le b_0\}}\min(b_{\min}^{-\gamma},|x|^{-\gamma}),
                           \qquad b_{\min}=C'\delta^{1+\sigma}.
\]
Layer integration gives an integral against \(p_T^\delta\) of at least \(c\log(b_0/b_{\min})\). Its own \(L^{p_*',q'}\) norm is \(O((1+\log(b_0/b_{\min}))^{1/q'})\), by rearrangement since \(\gamma=1/p_*'\), including \(q'=\infty\). Lorentz Hölder gives the asserted cutoff norm lower bound. In the limit the same test with \(b_{\min}\downarrow0\) rules out every finite Lorentz index at \(p_*\). These are density-norm obstructions for a row whose classical Hölder conclusion is already valid; the unrestricted classical problem is unchanged.