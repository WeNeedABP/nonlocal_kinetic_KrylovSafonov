# The logarithmic near-meeting budget for sharp small-exponent profiles

Date: 2026-10-27. Author: `/root/near_local_audit`.
The basic logarithmic-moment observation was also derived by
`/root/viscosity_approximation` and communicated during this calculation.
The fixed-mass transport bound and the integrated scale criterion below
are included explicitly. Status: elementary written derivation; separate
review requested. No projected-overlap lower bound is proved.

Inputs for the actual-law application: STF/WCE/WCR, TVA/TRC, and
`sharp_anchor_clipping_first_jump_overlap_20261027a.md` (SAC).

## LNM1. A measure lemma with the precise modulus constant

Put \(p=1+\sigma\). Let \(0<\alpha<\min(1,\sigma)\), and let
\(m_\alpha(t,x)\in[0,1]\) be a measurable receiving-fibre mean on a
fixed compact physical time/space region. Suppose

\[
 |m_\alpha(t,x)-m_\alpha(t,y)|
 \le (1+L\alpha)|x-y|^{\alpha/p}+E\alpha,                 \tag{LNM1.1}
\]

where \(L,E\) are independent of \(\alpha\). Let \(\mu_\alpha\)
be a finite positive measure on records \((t,x,y)\), with the **same
physical time** in both entries, satisfying

\[
 \mu_\alpha(1)\le M_0,
 \qquad
 \int[m_\alpha(t,x)+1-m_\alpha(t,y)]\,d\mu_\alpha
 \le D\alpha.                                             \tag{LNM1.2}
\]

No density, independence, or Markov assumption is imposed on this
measure. Set \(r=|x-y|\) and
\(C_0=D+(L+E)M_0\). Then

\[
 \int (1-r^{\alpha/p})_+\,d\mu_\alpha\le C_0\alpha.     \tag{LNM1.3}
\]

Indeed, for \(r<1\), (LNM1.1) bounds
\(m_\alpha(t,y)-m_\alpha(t,x)\) by
\(r^{\alpha/p}+(L+E)\alpha\). Rearrange and integrate, using
nonnegativity of the deficit in (LNM1.2). For \(r\ge1\), the
integrand in (LNM1.3) vanishes.

A modulus constant fixed strictly larger than one is not interchangeable
with \(1+L\alpha\): its loss would be of order one here. Likewise an
uncontrolled approximation error cannot be hidden in (LNM1.1).

## LNM2. Truncated logarithmic moments and the exact scale condition

Write \(\mathcal L(r)=\log_+(1/r)\), with
\(\mathcal L(0)=+\infty\), and let \(c_*=1-e^{-1}\). Since
\(1-e^{-s}\ge c_*\min(s,1)\) for \(s\ge0\), (LNM1.3) gives

\[
 \int\min\left\{\mathcal L(r),\frac p\alpha\right\}
       d\mu_\alpha\le \frac{pC_0}{c_*}.                    \tag{LNM2.1}
\]

In particular,

\[
 \mu_\alpha\{r<\delta\}
 \le\frac{C_0\alpha}{1-\delta^{\alpha/p}},
                  \qquad0<\delta<1.                       \tag{LNM2.2}
\]

If \(\alpha_n\downarrow0\) and these measures converge weakly on
the fixed compact record region, every limit \(\mu\) satisfies

\[
                 \int\mathcal L(r)\,d\mu\le pC_0/c_*.
                                                                  \tag{LNM2.3}
\]

For the proof, \(\min(\mathcal L(r),N)\), with value \(N\) at
\(r=0\), is bounded and continuous for each fixed \(N\). Pass to
the weak limit for fixed \(N\), then let \(N\uparrow\infty\).
In particular the limit has no diagonal atom.

There is a stronger integrated consequence than the pointwise
\(O(1/\log(1/\delta))\) small-ball bound. Tonelli gives

\[
 \int_{e^{-p/\alpha}}^1
       \mu_\alpha\{r<\delta\}\,\frac{d\delta}{\delta}
 \le pC_0/c_* .                                           \tag{LNM2.4}
\]

Thus a proposed lower estimate
\(\mu_\alpha\{r<\delta\}\ge b(\delta)\), uniform for all small
\(\alpha\) and all fixed \(0<\delta<\delta_0\), would require

\[
                    \int_0^{\delta_0}b(\delta)
                          \frac{d\delta}{\delta}<\infty.  \tag{LNM2.5}
\]

This integrated criterion concerns one chosen record measure for each
alpha, satisfying the lower bounds at every scale. Choosing a different
optimizing coupling separately for each delta does not permit this
integration. A common mixture may be used only with its mixture weights
and total deficit budget retained.

To see this without a weak-limit assertion, integrate first over any
fixed interval \([\varepsilon,\delta_0]\), take \(\alpha\to0\),
then let \(\varepsilon\downarrow0\). Polynomial lower bounds
\(b(\delta)=c\delta^\theta\) have a finite integral and are compatible
with this budget. A lower bound of order
\(1/\log(1/\delta)\) is already incompatible, even though its product
with \(\log(1/\delta)\) stays bounded. Unboundedness of that product
is sufficient for contradiction, but is not necessary.

This calculation only says what follows from these numerical estimates.
It is not a counterexample to a stronger PDE-specific use of a support
or crossing argument.

## LNM3. A fixed positive transport separation

Let \(m=\mu_\alpha(1)>C_0\alpha\), and put \(d_0=\min(1,r)\).
Equation (LNM1.3) says

\[
             \frac1m\int d_0^{\alpha/p}\,d\mu_\alpha
                      \ge1-\frac{C_0\alpha}{m}.
\]

Since \(0<\alpha/p<1\), Jensen's inequality yields

\[
 \int\min(1,|x-y|)\,d\mu_\alpha
 \ge m\left(1-\frac{C_0\alpha}{m}\right)^{p/\alpha}.       \tag{LNM3.1}
\]

For \(C_0\alpha/m\le1/2\), this is at least
\(m\exp(-2pC_0/m)\). If \(m\ge m_*>0\), the lower bound is
therefore structural and positive. It holds for **every** same-time
subcoupling satisfying the two marginal deficit bounds. In particular,
failure profiles exclude a sequence of such actual records with fixed
positive mass and bounded spatial transport cost tending to zero.

This supplies a precise weaker target than exact overlap. It still
requires an actual coupling or measure argument giving this spatial
transport convergence on a common physical clock; weak convergence of
arbitrary differently clocked records is insufficient.

## LNM4. Application to the actual residual processes of SAC

WCR, followed by fixed-radius clipping and TVA/TRC, supplies bounded
classical \(f_\alpha\in[0,1]\) with source and high/low initial
deficits \(O(\alpha)\). Approximate the fixed clipped profile on the
compact receiving region with uniform error \(o(\alpha)\). The common
clipping is one-Lipschitz, and its final affine range normalization has
slope at most one. Hence the receiving mean over one fixed absolute
velocity annulus satisfies (LNM1.1), with structural \(L,E\) (in fact
the limiting profile has \(L=E=0\)). No sharp seminorm for the classical
approximants themselves is assumed.

SAC's first independent testing jump gives physical-time residual
occupation measures \(\nu_{0,\alpha},\nu_{1,\alpha}\) for the same
residual kernel, with

\[
 \int m_\alpha\,d\nu_{0,\alpha}
       +\int(1-m_\alpha)\,d\nu_{1,\alpha}\le D\alpha.      \tag{LNM4.1}
\]

Any positive same-time record measure whose two projections are
submeasures of these occupations satisfies (LNM1.2). For example, under
any coupling of the two actual residual motions started at the common
physical time \(t_0\), one may use

\[
 E\int_0^{T\wedge\eta_0\wedge\eta_1} e^{-qs}
       \delta_{(t_0-s,X_s^0,X_s^1)}\,ds.                    \tag{LNM4.2}
\]

The marginal domination holds regardless of dependence between the two
motions. Averaging their initial velocities is permitted when their
averaged initial deficits have the stated bounds. The process kernels,
stopping regions, testing annulus, horizon, and receiving approximation
compacts are fixed before the small-exponent limit. There is no
comparison with a different kernel and no Lebesgue domination premise.

## LNM5. What this does and does not resolve

The first-jump deficit gives a uniform truncated logarithmic separation
budget for every actual same-clock record, and even a positive lower
bound on its bounded spatial transport cost when its mass is bounded
below. Ordinary fixed-scale support probabilities that decay as a
power of the target radius do not contradict that budget by themselves.

A positive diagonal mass, a nonintegrable scale-by-scale near-meeting
lower bound as in LNM2.5, or a fixed-mass same-clock spatial transport
cost tending to zero would give a contradiction. None of those lower
geometric statements is proved here. Any proposed controlled or
parameter-continuation construction must keep its deficit constant
uniform while obtaining one of these conclusions; allowing that
constant to diverge can make the positive lower bound in LNM3 vanish.
