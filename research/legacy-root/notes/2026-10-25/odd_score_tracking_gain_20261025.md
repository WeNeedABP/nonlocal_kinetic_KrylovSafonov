# Odd-score cancellation and supercritical density loss under inward tracking

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary lemma. This refines the robust-center drift
bound using the target's increment evenness. It yields a strict density gain
on a core-persistent actual segment, but it does not construct the required
multiscale anchor-chain recursion or pay core-entry flux.

## OST1 — The collision score vanishes exactly at its center

Let `chi:R^d -> R^d` be a fixed smooth compactly supported odd score, with
`chi(z)=z` near zero. Set `chi_r(z)=r chi(z/r)`. For each admissible even
increment kernel, acting on this test at a base velocity v,

\[
 L_k[\chi_r(\cdot-b)](b)=0.
 \tag{OST1.1}
\]

This is componentwise exact: the centered second difference at `v=b` is zero
for every increment. The coefficient may depend arbitrarily on the base
state and increment radius.

More precisely, for all v,

\[
 |L_k[\chi_r(\cdot-b)](v)|
 \le C\Lambda\min\{|v-b|r^{-\sigma},\ r^{1-\sigma}\}.
 \tag{OST1.2}
\]

For the first bound, keep the coefficient at the actual base v fixed and
compare the **test's** centered difference at `z=v-b` to its zero value at
`z=0`:

\[
 \delta_w^2\chi_r(z)
 =\int_0^1D_z\delta_w^2\chi_r(\theta z)\,z\,d\theta.
\]

The derivative score has bounded amplitude and second derivatives of size
`C r^(-2)`, so the integral of its centered difference against
`|w|^(-d-sigma)dw` is at most `C r^(-sigma)`. The second bound is the usual
bounded-score estimate split at `|w|=r`. Taking the smaller bound proves
OST1.2. **No comparison between coefficients at two base velocities is made.**
The same estimates hold for a symmetrically truncated increment operator,
by integrating the same absolute majorants over a smaller set.

## OST2 — Every robust-center drift term becomes small with the core error

Use a positive spatial posterior with logarithmic derivative bound
`|grad phi_delta|<=C_phi phi_delta/delta`. Let `b(t,x)` be a local score root

\[
 \int\chi_r(v-b)\phi_\delta(x-y)\,d\mu_t(y,v)=0,
 \tag{OST2.1}
\]

and assume at that base point

\[
 P_{\delta,t,x}(|V-b|\le\gamma r)\ge1-\epsilon_0,
 \tag{OST2.2}
\]

with gamma inside the score's linear core and epsilon_0 small enough that
the **normalized** root derivative matrix
`m_delta^(-1) integral Dchi_r(v-b) phi_delta dmu_t` is invertible with inverse
norm at most two. The unnormalized root matrix consequently has inverse
norm at most `2/m_delta`.
Allow bounded killing `0<=q<=Q`.

Integrating OST1.2 gives the refined collision numerator

\[
 {1\over m_\delta}\left|
 \int\phi_\delta L_k[\chi_r(\cdot-b)](v)d\mu_t\right|
 \le C\Lambda(\gamma+\epsilon_0)r^{1-\sigma}.
 \tag{OST2.3}
\]

The compact support of the score gives the other two bounds:

\[
 |\nabla_x b|\le
 C(\gamma+\epsilon_0){r\over\delta},
\]
\[
 |(\partial_t+b\cdot\nabla_x)b|
 \le C\left[
 (\gamma^2+\epsilon_0){r^2\over\delta}
 +\Lambda(\gamma+\epsilon_0)r^{1-\sigma}
 +Q(\gamma+\epsilon_0)r\right].
 \tag{OST2.4}
\]

For completeness, differentiating OST2.1 in x produces the first inequality
after multiplying by the inverse root matrix. Its numerator is bounded by
`C m_delta (gamma+epsilon_0)r/delta`. Applying the full kinetic weak equation
to the score and then differentiating along `partial_t+b dot grad_x` gives
the material derivative. The transport numerator has size at most
`C m_delta (gamma^2+epsilon_0)r^2/delta`, because both factors `v-b` and
`chi_r(v-b)` are small in the core and compactly supported elsewhere.
The killing numerator is at most `Q m_delta(gamma+epsilon_0)r`.
OST2.3 bounds the collision numerator. This reconstructs OST2.4 directly.

The statement is local on a root branch with the differentiability/AC chain
rule used in RKC. It assumes no first or second velocity moment. In the
first-large-jump killed family, use the actual truncated jump operator in
OST2.3 and its bounded killing rate in the last term; OST1.2 remains valid.

## OST3 — Slow inward tracking versus fixed core-mass damping

Now use the compatible radial bump/score pair
`chi=-grad psi/(2c_psi)`, with `psi=1-c_psi|z|^2` near zero, and let

\[
 Z(t,x)=\int\psi((v-b(t,x))/r)\phi_\delta(x-y)d\mu_t(y,v).
\]

In dimension one, KCD gives the actual-path damping below. Its same direct
calculation also works in higher dimensions: use a radial bump, the centered
second-difference annulus bound, `|v-b|<=A r`, and
`|grad_x Z|<=C Z/delta`. In every dimension, for
`delta>=L r^(1+sigma)` with L sufficiently large and for small fixed core
parameters as above,

\[
 {d\over dt}\log Z(t,X_t)\le-\kappa r^{-\sigma}
 \tag{OST3.1}
\]

on actual segments staying in the root/core region and in a fixed O(r)
velocity neighborhood. Here `kappa>0` can be fixed in terms of
`d,sigma,lambda,Lambda` and the chosen profile; it does **not** tend to zero
when gamma and epsilon_0 are decreased further below their thresholds.
Negative mass damping comes from a fixed annulus of jumps leaving the bump;
the same annulus keeps its fixed lower bound as the core narrows.

Fix the post-jump velocity `B=V_s`. Suppose on `[s,t_1]` that

\[
 |V_t-B|\le\eta r,
 \qquad a r\le E(t):=|B-b(t,X_t)|\le A r
 \tag{OST3.2}
\]

for fixed `0<a<A`, and that the same core and root persist. Then the actual
velocity stays in an `(A+eta)r` neighborhood of b. OST2.4 gives

\[
 \left|{d\over dt}\log E(t)\right|
 \le\beta r^{-\sigma},
 \quad
 \beta=C_{a,A,\eta}(\gamma+\epsilon_0)
               (\Lambda+L^{-1}+Qr_0^\sigma),
 \tag{OST3.3}
\]

for `r<=r_0`. The norm E is AC and stays away from zero, so this chain rule
does not require a fixed direction of the vector gap.

If `E(t_1)<=theta E(s)` for `0<theta<1`, then

\[
 t_1-s\ge{r^\sigma\over\beta}\log(1/\theta).
\]

Combining this elapsed-time lower bound with the independent actual damping
OST3.1 yields

\[
 \boxed{\qquad
 Z(t_1,X_{t_1})\le
 \theta^{\kappa/\beta} Z(s,X_s).
 \qquad}
 \tag{OST3.4}
\]

The exponent `kappa/beta` can be made larger than any prescribed fixed number
by selecting the core width and outside-core mass sufficiently small, with
the ellipticity tuple held fixed. This multiplication is justified by an
elapsed-time bound; it is **not** obtained by multiplying two unrelated
upper bounds on the same density ratio.

## OST4 — Conditional use in a physical-scale chain

This paragraph uses one spatial dimension, as in the original MCT/MSC
physical-scale density comparison. OST1--OST3 above retain their stated
all-dimensional scope.

At geometric scales `r_(j+1)=r_j/q` and
`delta_j=L r_j^(1+sigma)`, the positive polynomial kernels obey
`m_(delta_(j+1))<=q^(1+sigma)m_(delta_j)`. Their window lengths obey
`h_(j+1)=q^(-sigma)h_j`. If an actual, correctly ordered transition also
has the core persistence and inward gap contraction needed for OST3.4 with
`theta=1/q`, its density drop has power `q^(-kappa/beta)`, stronger than
the critical `q^(-1)` when `kappa/beta>1`.

Here OST3.4 controls the core mass Z. To convert it to the spatially smoothed
mass, retain

\[
 c_{\rm core}m_\delta\le Z\le m_\delta,
 \qquad c_{\rm core}=1-C\gamma^2-\epsilon_0>0,
\]

with C determined by the fixed quadratic bump profile. Thus the corresponding
m_delta drop is at most `c_core^(-1)q^(-kappa/beta)`. Combined with the
smoothing comparison and window-length ratio, the conditional time-weighted
mass contraction factor is

\[
 c_{\rm core}^{-1}q^{1-\kappa/\beta},
 \tag{OST4.1}
\]

which is strictly below one once beta is chosen sufficiently small. Dropping
the core comparability factor would overstate the displayed transition.

This identifies a possible strict gain for a time-weighted density chain.
It does not assert that those transitions partition or dominate the actual
Palm emission measure. Core failures, velocity jumps breaking the good
segment, root continuation, and transition multiplicity still need an actual
chain/Carleson argument. The all-shell projected estimate remains open.

Independent review of this file is pending.
