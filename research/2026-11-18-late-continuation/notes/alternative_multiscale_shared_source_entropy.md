# A whole shell block charges the same actual entropy tail once

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **BTR31**, version 1.
Status: derived block response and explicit copy-scale remainder budget;
independent audit requested. The unrestricted target remains open.

This note addresses whether summing the free-baseline Duhamel formula
for all shells at once avoids the changing-prior issue in a succession
of rough-head laws. It does avoid that issue and improves the elementary
sum of entropy debits. The available entropy estimate still does not
give the required uniform tail control.

The complete VMR31 v1 (`2bf7abb926820e40dbe04412ee5fe4e3ce945a88`),
EAD (`c768eb6483a15983af4500de266b21f73296f129`), FRA
(`2f510031b18ab0f23d485fe1b806a6c45185c454`), HFA
(`c925537ab77f4b2a0c4c42ca44f89dcf37324e93`), and THF
(`eff91afb0c68f258a3da65c19a9ef658eb9bef95`) were read. VMR's operator
part is independently audited in
`../audits/communication_audit_velocity_moment_shell_operator.md`,
blob `784d6e62d7a968627c433a5882af18207c1db956`. The entropy arguments
below import the stated copy-score input of EAD, rather than claiming
a new proof of that primary-source estimate.

## 1. The exact common-source block

Work in the scalar setting and notation of VMR. Put

\[
M_j=2^j,\qquad E_j=\{2^{-j}<|w|<2^{1-j}\},\qquad
\kappa=\min(1/2,2-\sigma)>0.
\tag{BTR1}
\]

Endpoint changes of the annuli have zero Levy measure. Fix a finite
block `J<=j<=N`, with `J>=1`, and any bounded increment-even
`B_j(t,z,w)`, supported on `E_j`, with common bound `B_*`. For one and
the same nonnegative phase density `f(t,z)`, of mass one at almost
every time in `[0,H]`, define

\[
\mathcal T_{J,N}f
 =\sum_{j=J}^N\int_{E_j}
            \mathcal R_{w,\psi}^H(B_j(\cdot,w)f)\,\nu(dw).
\tag{BTR2}
\]

This is the exact source block for the actual adjoint Duhamel identity
when the actual multiplier has these deviations from a constant row.
All summands use the **same actual law**. There is no intermediate law,
no replacement of an old rough coefficient by a coefficient frozen at
another state, and no weak-limit passage through a merely Borel factor.

Choose `0<a<2 kappa log 2`, and put `b=kappa log 2-a/2>0`. At shell
`j`, split that same `f` at `L_j=exp(a j)`. The low part has squared
`L^2` norm at most `H L_j`. VMR3 followed by the shell integral gives
its local output bound

\[
C_{H,K,\psi}B_*\,2^{-\kappa j}e^{aj/2}.
\]

The high part uses VMR2; the integral of `|w|^sigma nu(dw)` on each
annulus is a constant independent of `j`. Tonelli therefore sums all
high debits exactly into

\[
\int_0^H\!\int f(t,z)\,
 n_{J,N}(\log_+ f(t,z))\,dz\,dt,
\quad
n_{J,N}(y)=\#\{j\in\{J,\ldots,N\}:aj<y\}.
\tag{BTR3}
\]

Thus

\[
\boxed{\quad
\|\mathcal T_{J,N}f\|_{L^1(K)}
 \le C B_*
 \left[e^{-bJ}+\int f\,n_{J,N}(\log_+f)\right].
\quad}
\tag{BTR4}
\]

The second term counts each large-density point by the number of
shell thresholds it actually exceeds. It is not the crude repeated
charge `sum_j E(f)/(a j)`.

## 2. Exact entropy-tail and block-count consequences

Write `m=N-J+1`. Directly from the counting function,

\[
n_{J,N}(y)
 \le\min\left(m,\frac{(y-a(J-1))_+}{a}\right),
\qquad
n_{J,N}(y)\le\frac{m}{aN}y.
\tag{BTR5}
\]

For the second inequality, if the last exceeded index is `k<=N`,
then `n=k-J+1`, `y>ak`, and
`(k-J+1)/k<=m/N`; after the last threshold the same bound holds.
The case where no threshold is exceeded is immediate.

Two useful consequences of BTR4 are therefore

\[
\|\mathcal T_{J,N}f\|_{L^1(K)}
 \le C B_*\left[e^{-bJ}
       +\frac1a\int f(\log_+f-a(J-1))_+\right],
\tag{BTR6}
\]
\[
\|\mathcal T_{J,N}f\|_{L^1(K)}
 \le C B_*\left[e^{-bJ}
       +\frac{m}{aN}\mathcal E(f)\right].
\tag{BTR7}
\]

For a fixed entropy-integrable density, BTR6 tends to zero as `J`
increases, uniformly in the upper cutoff `N`. More generally it tends
to zero for a family whose positive entropy has uniformly vanishing
density tails. This conclusion concerns the whole infinite tail of
the free-baseline source at once.

For an actual law containing only the block of `m` shells, EAD gives
`E(f)<=C(1+m)`: the fixed constant factor is `a_0`, and each bounded
remainder annulus costs a constant in the critical logarithmic mark
weight. BTR7 then gives

\[
\|\Pi_\psi f-\Pi_\psi f_*\|_{L^1(K)}
 \le C\left[e^{-bJ}+\frac{m(1+m)}{J+m-1}\right].
\tag{BTR8}
\]

In particular blocks with `J->infinity` and `m=o(sqrt(J))` have
vanishing actual weighted-moment response, with arbitrary coefficients
inside every shell. The conditional mean and covariance consequences
follow exactly by VMR19--21. This is a proper block-family statement;
the unrestricted kernel has no such shell-count hypothesis.

If the same actual law contains all shells `1,...,N`, the only supplied
entropy bound is `C(1+N)`. BTR6 is then an entropy-tail requirement which
that bound does not establish. BTR7 gives no vanishing tail estimate
for a tail of length comparable to `N`. The obstruction is **linear
entropy growth and missing tail control**, not an exponential dependence
hidden in EAD's constant.

## 3. What the copy-scale calculation actually localizes

The EAD rectangle can be kept at a positive lower copy time `h_0`.
Its remainder term is integrated only over `h_0<h<1`. For a fixed
actual remainder `r(t,z,w)`, EAD3 gives the corresponding bound

\[
\mathcal E(P_{h_0}\rho)
 \le C\left[1+\int_0^H\!\int\rho_t(dz)
              \int |r(t,z,w)|^2 I_\sigma(h_0,|w|)\nu(dw)dt\right],
\tag{BTR9}
\]
\[
I_\sigma(h_0,u)=\int_{h_0}^1
                    \min(1,u^2 h^{-2/\sigma})\,dh.
\tag{BTR10}
\]

Here `P_h` is the actual two-oblique observation of FRA/EAD, not a
replacement physical law. The physical initial entropy edge is
`O(1+|log h|)` and integrable in `h`; the terminal lower entropy and
the copy-time-one edge remain bounded. The fixed factor's auxiliary
potential is bounded as before. Thus keeping `h_0` rather than sending
it to zero introduces no additional divergent boundary term in BTR9.
No physical coefficient label is changed while the copy variable varies.

For a shell of size `u~2^{-j}`, multiply BTR10 by its rate `u^-sigma`.
Elementary integration gives

\[
\int_{E_j} I_\sigma(h_0,|w|)\nu(dw)
 \le C\min\left(1,
               (2^{-j}h_0^{-1/\sigma})^{2-\sigma}\right).
\tag{BTR11}
\]

For `u^sigma>=h_0`, use `I<=C u^sigma`. For `u^sigma<h_0`, integrate
`u^2 h^(-2/sigma)` to get
`I<=C u^2 h_0^(1-2/sigma)`, which is the second case.

Consequently, on a fixed actual law with bounded coefficients on any
number of dyadic shells,

\[
\mathcal E(P_{h_0}\rho)
 \le C\left[1+\sum_{j\in\mathcal J}
       \min\left(1,(2^{-j}h_0^{-1/\sigma})^{2-\sigma}\right)\right].
\tag{BTR12}
\]

For all dyadic shells the sum is only `O(1+log(1/h_0))`: shells below
the observation scale are geometrically damped, while shells resolved
by that observation each cost one. This is the precise available
localization. It does **not** control the entropy tail of the unsmoothed
actual density in BTR6 uniformly as the cutoff is removed.

## 4. Remaining obligation

An all-at-once free-baseline sum is legitimate and charges the shared
positive entropy tail once. The currently available copy rectangle
localizes the number of resolved coefficient channels, but still permits
an additional unit of phase information at every resolved scale.
It supplies no bound for

\[
\sup_N\int f_N(\log_+f_N-R)_+\longrightarrow0
\quad\text{as }R\longrightarrow\infty,
\tag{BTR13}
\]

nor a substitute controlling just the receiving velocity moments.
The numerical implication cannot be inferred from a linear entropy
bound alone: a unit-mass density constant `exp(cN)` on a set of volume
`exp(-cN)` has entropy `cN` and a large counting debit in BTR3. This
example checks only that proposed functional inference. It is not
asserted to be an actual law in the original coefficient class.

The next useful action is to find a genuinely source-sensitive payment
for projected velocity-moment concentration or for the unresolved
copy-scale coefficient information. One may not insert a separate
shell-local entropy, a changed prior, or an unproved continuity passage
through the old rough coefficient to obtain that payment.
