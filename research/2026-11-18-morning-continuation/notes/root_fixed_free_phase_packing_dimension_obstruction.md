# A contrast-independent dimension obstruction for a fixed free-phase carrier

**SFD29 v1, 18 November 2026.** Let \((X_t,V_t)\) be an actual conservative kinetic jump law with \(X'=V\), arbitrary initial distribution, zero continuous martingale and zero velocity drift under symmetric truncation. Its predictable increment-even jump multiplier is bounded between \(\lambda,\Lambda\) relative to \(|w|^{-d-\sigma}dw\,dt\), \(0<\sigma<2\). Fix a unit \(e\), an ordinary physical-time strip \(0<t_0<t_1\le1\), and set
\[
    Z_t=(A_t,B_t)=(e\cdot(X_t-tV_t),e\cdot V_t),\qquad
    P_t(a,v)=a+tv,\qquad
    \Gamma(S)=\int_{t_0}^{t_1}\Pr(Z_t\in S)\,dt .
\]
An origin shift of the time in \(A_t\) merely shears the plane. Reverse flight is obtained by changing the sign of \(v\). Write
\[
    d_*=\frac{\sigma}{2(1+\sigma)},\qquad
    \gamma_*=\frac1{1+\sigma}.
\]

1. Every Borel subset of the plane of packing dimension \(<d_*\) has zero \(\Gamma\)-measure. The lower dimension \(d_*\) is independent of the ellipticity contrast.
2. More quantitatively, let \(K\) be compact, of bounded diameter, and have a covering by \(N(K,u)\le M u^{-d_0}\) Euclidean balls of radius \(u\) for each \(0<u\le1\), with \(0\le d_0<d_*\), \(M\ge1\). Then
\[
                \Gamma(K_\delta)\le C M^2\delta^c,\qquad 0<\delta\le1 . \tag{1}
\]
Here \(K_\delta\) is the Euclidean \(\delta\)-neighborhood. The positive exponent and constants may depend on the fixed tuple, strip, \(d_0\), and diameter. They are uniform in the location of \(K\) and the starting distribution.
3. At the critical dimension a logarithmic covering gain suffices. If \(N(K,u)\le M u^{-d_*}[\log(e/u)]^{-p}\) for all sufficiently small \(u\), with \(p>d_*\), then \(\Gamma(K)=0\).

The ordinary physical average is essential to this proof. For each fixed physical time, the asserted joint law is the original one, including its correlations. The argument uses neither independent spatial smoothing nor a density hypothesis.

## Almost every physical slope separates the set

Choose \(\gamma_*<\gamma<1-2d_0\). For \(L\) sufficiently large, outside a set of physical times of Lebesgue measure
\[
               \le C M^2 L^{-(1-2d_0)/\gamma},                    \tag{2}
\]
the inequality \(|z-z'|\le C L|P_tz-P_tz'|^\gamma\) holds for every \(z,z'\in K\). To see this, sort nonzero differences into bands \(r/2<|z-z'|\le r\), with dyadic \(r\) descending from a fixed bound for the diameter. Put \(u=c(r/L)^{1/\gamma}\), so \(u\ll r\) and \(u\le1\). Cover \(K\) at resolution \(u\), choosing centers from \(K\) and adjusting constants if necessary. A pair violating the asserted inverse bound has two centers with mutual distance comparable to \(r\) and with \(|\Delta a+t\Delta v|\le C u\). In the bounded time interval this is possible only if \(|\Delta v|\ge c_1r\), taking \(L\) sufficiently large for the finitely many large bands as well. The bad-time interval for these centers has length \(\le C u/r\). At most \(C M^2u^{-2d_0}\) pairs occur. Summation gives (2) by convergence of \(\sum_r r^{(1-2d_0)/\gamma-1}\).

For each good \(t\), \(P_t\) is injective on \(K\). On the compact \(P_tK\), the function \(P_t(a,v)\mapsto v\) has Hölder constant \(C L\) and exponent \(\gamma\). Extend it to the line with that constant, e.g. by the infimum of \(v+C L|x-P_tz|^\gamma\) over \(z=(a,v)\in K\), and call the extension \(b_t\). This explicit choice is Borel jointly in \(t,x\). Compactness also makes the exceptional times measurable, or one can use the union of the covering intervals above. Since \(P_t Z_t=e\cdot X_t\), the event \(Z_t\in K_\delta\) at any good time implies
\[
              |B_t-b_t(e\cdot X_t)|\le C(\delta+L\delta^\gamma). \tag{3}
\]

## Uniform near-graph bound with a growing Hölder constant

From the genuine projected interval bound [WRC29](root_warmed_reference_critical_exceptional_phase_volume.md), on a true interval of duration \(h\), conditional at its start, the probability that \(B_t\) lies in an interval of radius \(u\) and start-measurable center is at most \(C\min(1,(u/h^{1/\sigma})^\kappa)\) for some structural \(\kappa>0\). The compensated small-jump second moment and the outer-jump count yield \(\Pr(\sup_{q\in[t-h,t]}|V_q-V_{t-h}|>D\mid\mathcal F_{t-h})\le C hD^{-\sigma}\). Both bounds apply to the actual row.

Let \(\theta=\gamma/2\), \(s=\delta^\theta\), \(h=s^\sigma\), and \(L=\delta^{-\varepsilon}\), with \(\varepsilon>0\) small enough that
\[
 \gamma-\varepsilon-\theta>0,\qquad
 \theta\bigl((1+\sigma)\gamma-1\bigr)-(1+\gamma)\varepsilon>0 .
\]
For small \(\delta\), \(h<t_0\). Write \(F=e\cdot (X_{t-h}+hV_{t-h})\). The conditional probability of \(|e\cdot X_t-F|>\delta^{-\varepsilon}s^{1+\sigma}\) is \(\le C\delta^{\varepsilon\sigma}\) by the maximal estimate and integration of \(X'=V\). On its complement and (3),
\[
 |B_t-b_t(F)|\le C\{\delta+
       \delta^{\gamma-\varepsilon}
       +\delta^{\theta(1+\sigma)\gamma-(1+\gamma)\varepsilon}\}
       \le C s\,\delta^{c_1}
\]
for a \(c_1>0\). The velocity interval has a center known at the start of the last leg. Its unconditional probability is \(\le C\delta^{c_1\kappa}\), independently of the spatial excursion test. Adding the excursion probability gives the uniform bound at each good \(t\). Integrate, use (2) and enlarge the constant for the bounded range of larger \(\delta\). This proves (1). A set of packing dimension \(<d_*\) is countably covered by bounded sets of upper box dimension \(<d_*\) (the countable-cover characterization in Euclidean space). Taking each bounded closure preserves its upper box dimension. Applying (1) to each closure proves assertion 1.

## The logarithmic endpoint

Set \(\gamma=\gamma_*=1-2d_*\). In each small distance band now choose
\[
         u=c (r/L)^{1/\gamma}[\log(e+L/r)]^{-1}.
\]
Use constants depending on the fixed diameter. Here \(u^\gamma[\log(e/u)]^\gamma\) is comparable to \(r/L\), so outside the union of bad intervals every distinct pair satisfies
\[
 |z-z'|\le C L\, |P_tz-P_tz'|^\gamma
                     [\log(e/|P_tz-P_tz'|)]^\gamma                 \tag{4}
\]
at sufficiently small projected distances. The same conclusion at larger projected distances follows from bounded diameter after a constant adjustment. The total exceptional length is at most
\[
 C M^2 L^{-1}\sum_{r}
       [\log(e+L/r)]^{-\gamma-2p},
\]
up to a finite number of large-band terms or an enlarged initial constant in the entropy bound. This follows directly from \(r^{-1}u^{1-2d_*}[\log(e/u)]^{-2p}\). Since \(2p+\gamma>1\), this bound tends to zero as \(L\to\infty\). Consequently for almost every \(t\) some finite inverse constant works (one may take integer \(L\to\infty\)). The modulus \([h\log(e/h)]^\gamma\) is concave and increasing for \(h\le1\) and extends as a constant past 1. A large constant handles projected distances past the cutoff. It defines a subadditive modulus for the same infimum extension. Thus \(K\) at each good time lies on the velocity graph \(B=b_t(e\cdot X)\) with precisely the logarithmic modulus in [GVC29, (3)](geometry_critical_velocity_graph_terminal_nonconcentration.md). Its true terminal mass at that fixed \(t\) is zero, including at logarithmic exponent \(\gamma_*\). Integration proves assertion 3.

At positive occupation a common deterministic free-phase carrier must therefore have packing dimension at least \(d_*\). A residual set of forecast horizons with separate low Hausdorff dimensional receivers, as in [RHD29](geometry_residual_horizons_common_phase_decoder.md), can coexist with this conclusion. No unrestricted comparison of two colored occupation measures follows just from their dimension.
