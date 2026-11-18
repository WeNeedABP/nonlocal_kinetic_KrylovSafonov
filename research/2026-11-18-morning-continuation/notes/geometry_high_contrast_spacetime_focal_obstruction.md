# A high-contrast focal layer excludes the small-contrast spatial Krylov exponent

18 November 2026. HFL29 v1. Time-averaged consequence of HFP29 v1
(2dc370a92b11b428d032105262af5e03e1411552). Independent review
requested. The exact classical Hölder target is not refuted.

## Actual positive-time occupation

Fix \(d,\sigma,\beta\) as in HFP29. Use its single deterministic
\([\lambda,1]\)-row and genuine law. Extend it beyond its focus \(T\)
with the constant row as in its construction. Choose a fixed positive
buffered strip containing a neighborhood of \(T\), for instance
\([T/2,3T/2]\). There are spacetime cylinders \(E_n\) such that,
writing \(r=2^{-n}\),
\[
 |E_n|\asymp r^{\,\sigma+d(1+\sigma)},\qquad
 \mu^{t,X}(E_n):={\mathbb E}\int 1_{E_n}(t,X_t)\,dt
                       \ge c r^{\sigma+\beta}.                      \tag{1}
\]
The same lower bound holds with the actual velocity restricted to
\(B_{Cr}\) at the observation and with the complete successful
prehistory in a fixed compact.

Indeed take \(I_n=[t_n,T]\) and
\(E_n=I_n\times B_{C r^{1+\sigma}}\), where \(t_n\) is HFP's \(n\)-th
block entrance. Its true remaining duration is \(H r^\sigma/(1-2^{-\sigma})\).
By HFP there is probability at least \((1-\delta)^n\ge r^\beta\)
of all the first \(n\) stage successes. In the proof of each one
the successful event with a uniform path compact already has the
stated probability \(1-\delta\); retain those events stage by stage
at the corresponding scales. Conditional on successful entrance,
the original maximal estimate over **the entire interval** \(I_n\)
has probability at least \(3/4\) of
\(\sup_{I_n}|V_l-V_{t_n}|\le C r\).
On their intersection all \(t\in I_n\) satisfy \(|V_t|\le C' r\)
and \(|X_t|\le C' r^{1+\sigma}\) simultaneously. Integrating time
gives (1), with a slightly enlarged open ball and all sufficiently
large \(n\). Every such interval is inside the specified positive strip.

Consequently this one law has no estimate
\(\mu^{t,X}(E)\le C|E|^\theta\) for any
\[
                \theta>\frac{\sigma+\beta}{\sigma+d(1+\sigma)} .
                                                                    \tag{2}
\]
In particular, given any fixed \(d,\sigma\), first choose \(\beta>0\)
small enough that (2) applies at
\(\theta_0=\sigma/(2\sigma+d-1)\), and then fix HFP's positive
\(\lambda\). Such a choice exists because
\(\sigma+d(1+\sigma)>2\sigma+d-1\). This single fixed tuple and row
exclude extending the **particular exponent** of SPK29 (1) to arbitrary
contrast. Structural constants depending upon that tuple do not help
against the violating sequence of cylinders.

Likewise if \(\beta<[d+(d-1)\sigma]/2\), there is no spatial spacetime
\(L^2\) density for this law on the strip. Otherwise such a density
would imply the impossible exponent \(1/2\) by Cauchy--Schwarz.
More generally an \(L^p\) density for \(1<p\le\infty\), or a weak
\(L^p\) density for \(1<p<\infty\), is excluded as soon as
\(1-1/p>(\sigma+\beta)/(\sigma+d(1+\sigma))\).
These statements allow smaller positive small-set exponents depending
on the tuple, which suffice for CB7.

## Independent-copy concentration also persists over a positive time layer

Take two independent copies of this same law. With probability at
least \(c r^{2\beta}\), both successful compact histories and the
two maximal bounds above hold. Thus
\[
  \int_{T/2}^{3T/2}{\mathbb P}
      (|X_t-X'_t|\le C r^{1+\sigma},\
                  |V_t-V'_t|\le C r)\,dt
             \ \ge c r^{\sigma+2\beta}.                             \tag{3}
\]
In particular a two-copy natural phase rectangle *averaged over ordinary
time* does not generally have exponent \(d(2+\sigma)-1+\eta\), for any
\(\eta\ge0\), when \(\beta>0\) is chosen so
\(\sigma+2\beta<d(2+\sigma)-1\). This is possible in every dimension
since \(d(2+\sigma)-1-\sigma\ge1\).
The obstructed quantity in (3) is an unsubtracted nonnegative phase
collision mass. A signed shell, a source with its paid field variation,
or a weaker spacetime integrability exponent remains a distinct question.
