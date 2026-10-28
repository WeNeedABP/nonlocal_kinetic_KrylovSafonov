# Independent audit of the moving-frame all-order profile theorem

CANDIDATE_VERSION: `counterexample_probe_moving_frame_outflow.md` (MFO),
Git blob `71514f68ad3fd6000b85dcba9dc3983168c2663c`. Dependencies RRM, REX and ROS were
separately reconstructed in the preceding Riccati audits.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the complete MFO candidate, reconstructed its moving-frame
algebra and both outflow limits, and checked the parabolic source against
the primary PDF independently retrieved during the EEX audit. This is
written scrutiny, not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: bounded $C^2(\mathbb R)$ profiles satisfying
the exact one-dimensional Riccati Pucci sandwich, at all $0<\sigma<2$.
No conclusion for arbitrary kinetic space/time dependence is asserted.

VERDICT: NO_GAP_FOUND within the stated profile scope.

## 1. Moving-frame algebra and the uniform drift bound

With $c=\min(1,1/(4a))$, $T=c/R$, $h=T^{1/\sigma}$ and
$\xi(t)=R/(1+act)$, the denominator lies in $[3/4,1]$ on $[-1,0]$.
Direct differentiation gives $\xi'=-Ta\xi^2$. For
$u(t,y)=F(\xi(t)+hy)$, centered stable scaling gives
$M^\pm u=h^\sigma M^\pm F=TM^\pm F$, and

$$
u_t-d u_y=-Ta(\xi+hy)^2F'(\xi+hy),\qquad
d=2aT\xi y+aThy^2.
$$

Thus the candidate uses the correct backward flow and the correct drift
sign. On the unit cylinder, $h\le1$ and

$$ |d|\le(8/3)ac+ac\le11/12. $$

No exterior bound on $d$ is needed: the equation is local in its base
point, while its receiving tail sees the globally bounded function $F$.

## 2. The primary parabolic theorem applies, including terminal time

The primary source is Chang-Lara--Dávila,
[*Hölder estimates for non-local parabolic equations with critical drift*,
arXiv:1408.0676v1](https://arxiv.org/pdf/1408.0676), Definition 2.3 on
printed page 5 and Corollary 7.1 on page 37. Both were independently
retrieved and inspected for the earlier EEX audit. The corollary applies
to two parabolic extremal inequalities and gives interior Hölder control
on a cylinder including its terminal time. Use
$\lambda/(2-\sigma)$, $\Lambda/(2-\sigma)$ and drift parameter $1$.
Evenness cancels the annular first moment; the drift bound meets the
scale-adjusted condition for $\sigma\ge1$. Enlarging to that operator
class preserves both inequalities. The globally bounded, genuinely
time-dependent $u$ has uniformly bounded weighted tails and zero source.
Consequently its terminal spatial Hölder bound is uniform in $R$.

In particular this yields the claimed estimate in the ratio $|\eta|/h$.
When that ratio is rewritten as a power of $R$, its multiplicative
constant may depend on $a$ through $c^{-\alpha/\sigma}$, which is allowed
by the fixed-profile parameters and does not depend on derivatives of $F$.
No stationary large-drift compactness assertion is substituted for the
actual parabolic theorem.

## 3. A single polynomial receiving interval closes the outflow

Take $\ell_R=R^{-2}$. Since $2>1/\sigma$ for $\sigma\ge1$, eventually
$\ell_R\le h_R/2$, and the checked Hölder estimate gives a modulus tending
to zero with power $\alpha(2-1/\sigma)>0$.

At $\sigma=1$, the ROS error is
$C[R^{-1}+R^{-2}(1+\log(1+R^3))]$, which tends to zero.
At $1<\sigma<2$,

$$ \ell_R/R^{-2/(\sigma-1)}=R^{2/(\sigma-1)-2}\longrightarrow\infty, $$

so ROS's sufficiently large critical prefactor requirement is eventually
met. Its second error is exactly
$R^{-2}\ell_R^{1-\sigma}=R^{-2(2-\sigma)}\to0$.
The other error $R^{-\sigma}$ also vanishes.

The harmonic martingale stops at the first passage of $[R,\infty)$.
On the non-overshoot event its value lies within the controlled interval
$[R,R+\ell_R]$; on the complement boundedness pays the error. Thus, for
every fixed starting point, $|F(z)-F(R)|\to0$. Comparing two starts to
the **same** level $R$ proves constancy without first assuming or extracting
an endpoint limit. The condition $z<R/2$ needed by ROS holds eventually.

## Audited conclusion and preserved limitations

The new moving-frame argument covers all $1\le\sigma<2$, including the
formerly unpaid critical order. Combined with REX8/RRM at $0<\sigma<1$,
it proves the all-order bounded-classical Riccati profile Liouville theorem.
It therefore closes the specified one-dimensional degree-zero stationary
profile architecture. EEX remains a separate valid superunit proof, but
is no longer needed for this corollary. No unrestricted kinetic Hölder
estimate or fixed-parameter counterexample is obtained from these profile
results alone.
