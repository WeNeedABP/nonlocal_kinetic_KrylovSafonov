# Independent audit of the bounded common Doob law

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Target: **DBC31 v1**, `../notes/root_bounded_common_doob_law_and_forward_entropy.md`,
frozen blob `c0d1bd246570511502885160fdc1ba1c81bde8e1`.
Verdict: **NO_GAP_FOUND in the actual-law, forward-entropy, and stated
small-mark estimates.** No signed observation inequality or solution of
the unrestricted target is certified.

Read the full target and its CFR31 input
`f90baeb3bc9fbc4d07eb387a0014198c73a03b51`, independently audited in
`native_audit_common_fold_bounded_exponential.md`, blob
`b4df9a238e781eeabe75caded527fa910d27fd3b`. The complete CPB/DFB inputs
were read in that reconstruction. The following gives a direct entropy
proof that avoids a logarithmic-martingale integrability assumption.

## 1. Positive bounded density and actual receiver convention

The added time integral of the nonnegative original source has derivative
`-e_j` and no jump increment. Therefore the stopped corrected fold `F`
is a nonnegative supermartingale on the actual common law. Integrability
of its literal receiving value follows from the fixed-stage growth power
`2alpha<sigma` and the original row moment bounds. Independently of
the pointwise chain formula, conditional Jensen for the decreasing convex
map `exp(-kF)` proves that the process `H` kept at its literal positive
exit receiver is a bounded submartingale.

The jump compensators have continuous time intensity; continuous spatial
exit does not jump `H`. Thus its predictable increasing compensator `A`
is continuous. The phase martingale has no continuous part, and neither
does the martingale in the decomposition of `H`. At a fixed classical
stage each finite-horizon phase path has bounded range almost surely.
The deterministic field is continuous and positive there. Consequently
`H` is bounded below along each such path, after the appropriate local
compact exhaustion; the integral `C=int dA/H_-` is finite locally and
then on the finite stopped path.

The product rule gives

    D=(H/m0) exp(-C),       dD=exp(-C) dM/m0.

It is a positive local martingale with deterministic upper bound `1/m0`.
It is therefore a true bounded martingale, including the nonconstant
initial tilt `D0=H0/m0`. The new probability law is real and normalized.
The inequalities for entropy, total variation, original nonnegative
path tests, and the true box probability follow directly from that
bounded density. In particular the true receiver cannot be reset to zero
in this construction without changing the martingale argument.

## 2. Exact forward entropy by the density's convex formula

Write `r=H'/H` at a pre-exit physical mark and
`Psi(r)=r log r-r+1`. At such a jump `D'=D_- r`. For the convex function
`f(x)=x log x`, its jump Bregman remainder is exactly

    f(D_- r)-f(D_-)-f'(D_-) D_-(r-1)=D_- Psi(r).

Apply the ordinary localized jump formula under the original law `P`.
There is no continuous quadratic-variation term. The compensator of
the jump remainder is

    int D_- q Psi(r) nu(dw) dt.

The process `f(D)` is bounded above and below, since
`0<D<=1/m0` and `x log x` extends continuously to zero. Stop where
`D` is bounded below and where the other local bounds hold. The expected
localized identity passes to the limit: bounded convergence applies to
the terminal `f(D)`, while the compensators are nonnegative and increase
under an exhaustion. Predictable Bayes converts

    E_P int D_- q Psi(r) = E_Q int q Psi(r).

This proves DBC13, including its initial relative entropy, without ever
requiring uniform integrability of the martingale part of `log D`.
Since initial relative entropy is nonnegative and
`E_P D_H log D_H<=-log m0`, it also proves DBC14 with its correct law
and entropy orientation. No pointwise conversion from the old reverse
entropy is used.

## 3. Characteristics and the two small-mark estimates

The density jump ratio gives the actual compensator `q r nu dt` under
the changed law. Relative to the original symmetric truncation the new
velocity drift is `int w q(r-1)nu` on small marks. At each fixed source
localization the Lipschitz field increment gives
`r-1=O(|w|)`, so this first-difference expression is absolutely
integrable after multiplication by `w`. The transformed row is generally
asymmetric and is not asserted to remain in the original coefficient
class.

The dual inequality for both signs is

    x|r-1|<=Psi(r)+exp(x)-1-x,      x>=0.

For the negative sign, the corresponding dual is
`exp(-x)-1+x`, which is no larger than the displayed dual. With
`x=eta |w|<=1`, integration and the original bound `q<=Lambda'` give
DBC16. Minimizing in eta gives the square-root term in DBC17. If the
unconstrained minimizer exceeds `1/delta`, its defining inequality
implies `Lambda' H delta^(1-sigma)<=C K delta`, which pays the remaining
baseline term at the capped choice. This verifies both cases, including
the limit `K=0` by approximation.

Finally, `r x<=Psi(r)+exp(x)-1` with
`x=|w|^2/delta^2<=1`, multiplied by `delta^2`, proves DBC18 because
`exp(x)-1<=C x` on that interval. All expectations are under the new
actual law, with the original reference row used only inside the
proved entropy identity and its structural upper bound.

## Scope retained

This establishes a common actual Doob transform, a bounded likelihood,
and paid forward jump entropy on that transformed law. Transferring an
old weighted current requires its likelihood and positive finite-variation
factor. No conditional-in-birth moment estimate, uniform ellipticity of
the transformed row, comparison to a constant stable coefficient law,
or sign for the compatible observation dilation follows automatically.

