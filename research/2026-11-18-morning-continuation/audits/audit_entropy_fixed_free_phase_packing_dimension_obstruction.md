# Independent review of fixed free-phase packing and logarithmic covers

SFD29 v1 is the immutable source `016a1de56270886d893318281368aa6e82f49042` at `notes/root_fixed_free_phase_packing_dimension_obstruction.md`. I checked the scalar WRC29 test `955a7ed343a99226d30e4b59a594b14b0d19e28b` and GVC29 `41df6c353f72d9f7b4a04f34697a76c51ee56524`, including its logarithmic graph theorem and matching review `0831982c30a18acce223815b319b61b8a8a39316`.

**Verdict.** NO_GAP_FOUND in assertions 1–3, with the stated uniformity in the center, initial law and measurable predictable row. The dimension threshold \(d_*=\sigma/[2(1+\sigma)]\) is independent of contrast. The small positive exponent of the quantitative neighborhood bound can depend on contrast and on the strict gap \(d_*-d_0\). The logarithmic endpoint is a valid sufficient condition. A separate two-alternative proof below the references removes that log gain at the level of actual mass.

## Projected inverse on good times

Write \(R\ge\max(1,\operatorname{diam}K)\), and use distance bands \(r=R2^{-j}\). At net radius \(u=c(r/L)^{1/\gamma}\) we have \(u/r\ll1\) uniformly over these bands once \(L\ge L_0(R,\gamma)\). Moving the centers of a radius-\(u\) cover into \(K\) costs only a factor two in radius. If two points in the \(r\) band have projected separation at most a fixed multiple of \(u\), the two chosen centers have free-phase distance comparable to \(r\) and projected separation \(O(u)\). Their velocity gap satisfies \(|\Delta v|\ge c_I r\), since \(|\Delta z|\le|\Delta a+t\Delta v|+(1+\sup_I|t|)|\Delta v|\). Each center pair therefore forbids a physical-time interval of length \(O(u/r)\), and there are at most \(CM^2u^{-2d_0}\) pairs. The geometric series in band radius is
\[
 C M^2 L^{-(1-2d_0)/\gamma}
       \sum_{j\ge0}(R2^{-j})^{(1-2d_0)/\gamma-1},
\]
which converges for \(\gamma<1-2d_0\). This proves the asserted uniform exceptional length. At a time outside the union, every distinct pair has \(|P_t\Delta z|\gtrsim(r/L)^{1/\gamma}\) in its band, proving injectivity and the common inverse Hölder modulus. The extension \(b_t(x)=\inf_{(a,v)\in K}\{v+CL|x-a-tv|^\gamma\}\) equals \(v\) on the projected carrier at every such time; the infimum is jointly Borel, indeed continuous for compact nonempty \(K\), also defining values at bad times. For \(Z_t\in K_\delta\), comparison to a \(K\)-point at distance \(\le\delta\) gives (3). The magnitude of its \(a,v\) coordinates never enters the bound.

## Genuine last leg and quantitative uniformity

For fixed \(t\) write \(h=s^\sigma\), \(F=e\cdot(X_{t-h}+hV_{t-h})\). The exact difference \(e\cdot X_t-F=\int_{t-h}^t e\cdot(V_q-V_{t-h})\,dq\) has tail \(\le C\delta^{\varepsilon\sigma}\) at \(s^{1+\sigma}\delta^{-\varepsilon}\), by the true conditional velocity maximal bound at \(s\delta^{-\varepsilon}\). On its complement a terminal point in \(K_\delta\) gives
\[
 |e\cdot V_t-b_t(F)|
  \le C\{\delta+\delta^{\gamma-\varepsilon}
          +\delta^{\theta(1+\sigma)\gamma-(1+\gamma)\varepsilon}\}.
\]
Subtracting \(\theta=\gamma/2\) from the three exponents leaves strictly positive gaps when
\[
 0<\varepsilon<
 \min\{\gamma-\theta,\ \theta((1+\sigma)\gamma-1)/(1+\gamma)\}.
\]
This is possible by the lower strict inequality \(\gamma>1/(1+\sigma)\), equivalent to the room afforded by \(d_0<d_*\). Taking \(c_1\) no larger than those three gaps, the interval radius is \(\le C s\,\delta^{c_1}\). Its center is known at \(t-h\). The WRC conditional concentration bound controls this interval itself by \(C\delta^{\kappa c_1}\); there is no conditioning on having had the good spatial excursion. Adding back its complement gives the advertised terminal estimate at all good times.

Integrating adds a bad-time cost \(CM^2\delta^{\varepsilon(1-2d_0)/\gamma}\). Thus one can take any positive \(c\) no larger than the minimum of this exponent, \(\varepsilon\sigma\), and \(\kappa c_1\). The lower scale thresholds \(h<t_0\), \(L=\delta^{-\varepsilon}\ge L_0\) are independent of \(M\), the location of \(K\), and the starting state. Larger \(\delta\le1\) are absorbed using \(M\ge1\) and the total strip mass bound. A bounded set of upper box dimension strictly less than \(d_*\) has a finite all-scale covering constant at any strictly larger exponent below \(d_*\). Passing to its closure preserves upper box dimension. The countable upper-box cover characterization of packing dimension then proves assertion 1, without invoking a phase density.

## Critical logs, including the power on the graph modulus

At \(\gamma=\gamma_* =1-2d_*\), put \(J=\log(e+L/r)\). The net radius \(u=c(r/L)^{1/\gamma}/J\) satisfies \(\log(e/u)\asymp J\) and \((u\log(e/u))^\gamma\asymp r/L\), uniformly in all sufficiently small bands and large \(L\). Covering at \(u\) now charges at most
\[
 C M^2 r^{-1} u^{1-2d_*}[\log(e/u)]^{-2p}
       \le C M^2 L^{-1}J^{-(\gamma+2p)}
\]
to a band. With \(r=R2^{-j}\), this sum is finite if and only if \(\gamma+2p>1\), which is \(p>d_*\). It tends to zero as \(L\to\infty\). Any original small-\(u\) threshold is met by every net once \(L\) is sufficiently large depending on that threshold; the endpoint is qualitative. A time at which every integer-\(L\) inverse fails lies in every corresponding bad set, of lengths tending to zero. Nesting is unnecessary.

On a good time for one finite \(L\), invert the band relation via the increasing modulus \(\omega(h)=(h\log(e/h))^\gamma\) at \(0<h\le1\), with continuous value zero at zero and constant extension after one. This is concave: \(h\log(e/h)\) is increasing concave there, raising to \(\gamma\in(0,1)\) preserves those properties, and the left derivative at one is zero. Thus \(\omega\) is subadditive and the preceding infimum constructs a global scalar function with modulus \(CL\omega\), absorbing large distances with the bounded diameter. For physical \(x\in\mathbb R^d\) use \(b_t(e\cdot x)\), which has the same modulus by monotonicity. GVC29 (3) applies at this single deterministic time to the true law with logarithmic exponent exactly \(\delta=\gamma=1/(1+\sigma)\). The endpoint divergence in its proof is \(\sum 1/(j\log(j+2))\). It implies zero graph mass for each good time, independently of any temporal regularity or measurable choice of its inverse constant. The measurable quantity \(t\mapsto\Pr(Z_t\in K)\) therefore integrates to zero.

The strict \(p>d_*\) is the summability condition of this specific all-bands inverse-graph argument. It is not an optimal necessary covering hypothesis for the underlying true terminal law. LMC29 v1 `30e2a642b18bf4c20c782514689e1d30e2b9cb37` gives a separate proof of null occupation under the weaker \(\liminf_{u\downarrow0} u^{d_*}N(K,u)<\infty\), using two alternatives with one starting history and martingale convergence at infinitely many good scales. It also treats Hausdorff measure of exceptional physical times. The power estimate (1) for neighborhoods in the strict subcritical regime is separately verified above. Neither statement supplies overlap between two genuine endpoint laws.
