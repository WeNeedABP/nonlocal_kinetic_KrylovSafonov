# A sharp local estimate for one spatial Fourier mode

Written 26 October 2026 by `/root/fresh_target_attack`.

**Status: written and author-checked auxiliary theorem; independent review
pending. The unrestricted target remains unresolved.** The theorem below
allows the original kernel to depend arbitrarily on position. Its restriction
is on the solution: there is one spatial Fourier mode, with an arbitrary
time-dependent complex velocity amplitude. It does not apply separately to
the Fourier coefficients of a general solution.

Put `sigma=2s` and `a=sigma/(1+sigma)`. All constants below depend only on
`d,sigma,lambda,Lambda` and the displayed fixed interior margins.

## FTA1. Statement and precise dependencies

Suppose all target hypotheses hold and, on the whole receiving-velocity strip,

\[
 f(t,x,v)=\operatorname{Re}(e^{ik\cdot x}F(t,v)),\qquad k\in\mathbb R^d.
 \tag{FTA1.1}
\]

The complex amplitude is bounded and measurable on `[0,1] x R^d`, locally
`C^1` in time and `C^2` in velocity at equation bases, with these derivatives
continuous on compact interior sets. These local properties also follow from
the corresponding classical properties of `f` by evaluating at two fixed
positions with independent phases. Write

\[
 M=\|F\|_{L^\infty([0,1]\times\mathbb R^d)},\qquad
 H=\|h\|_{L^\infty(Q)}.
\]

There are structural `k_0>pi` and `C` such that, for `|k|>=k_0`,

\[
 \sup_{1/2\le t\le1,\ |v|\le1/2}|F(t,v)|
 \le C(M+H)|k|^{-a}.                              \tag{FTA1.2}
\]

At a temporal endpoint this uses the given classical one-sided value; the open
interior version suffices for the target. Since `|k|>pi`, the phases attained
by `x in B_1` cover the full circle. Therefore

\[
 M=\|f\|_{L^\infty(D)}.                            \tag{FTA1.3}
\]

The same phase-coverage argument justifies the equality for essential norms.
In particular, the spatial `C^a` seminorm of these single-mode solutions on
the displayed interior is at most `C(M+H)`. The exponent `a` in the amplitude
estimate and in this spatial conclusion is sharp; see FTA5.

The non-elementary input is precisely the cutoff-uniform Fourier block
estimate XH1.2 in `spatially_homogeneous_holder.md`, namely

\[
 \sup_v\left|\mathbb E_{t,v}\left[
 e^{-ik\cdot\int_0^r V_u\,du}\varphi(V_r)\right]\right|
 \le C_0 e^{-c_0r|k|^a}\|\varphi\|_\infty.         \tag{FTA1.4}
\]

Here the actual velocity process has any measurable increment-even kernel
`k(t,v,w)|w|^{-d-sigma}` in the same ellipticity interval, replaced by the
additive `lambda` kernel below a positive cutoff. The constants are uniform
in that cutoff and the starting physical time. The physical time in the
coefficient may run backwards; this is just another measurable time-dependent
coefficient. No position regularity or joint density bound is used.

The exact source of FTA1.4 was read in full at repository commit
`73df99743fbd1ce4c9654d31ca103b4982047cb9`, blob
`4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec`. It is an existing separately
reviewed repository result, not reproved here. The measurable approximate
selection below reconstructs the mechanism in HEG2 of
`harmonic_energy_gap.md` (blob `d69e84bccf91096ae165d9d20d87ef871b98af1d`)
for spatial, nonperiodic local-domain phases. No result for arbitrary
multiharmonic solutions is imported from HEG.

## FTA2. The position-dependent kernel can be replaced for this one mode

For fixed `(t,v)` in the equation region, let

\[
 Z_{t,v}=\left\{\frac12\int_{\mathbb R^d}
 \delta_w^2F(t,v)b(w)|w|^{-d-\sigma}\,dw:
 b(w)=b(-w),\ \lambda\le b\le\Lambda\right\}
 \subset\mathbb C.
 \tag{FTA2.1}
\]

This is a compact convex set. Indeed, the centered increment is absolutely
integrable: use the local velocity Hessian at small increments and boundedness
in the tails. Weak-star compactness for the finite measure
`|delta_w^2 F| |w|^{-d-sigma}dw` gives compactness; convexity is immediate.

Put

\[
 B(t,v)=\partial_tF(t,v)+i(k\cdot v)F(t,v).
\]

For almost every `(t,v)`, the original PDE and essential source bound hold
for almost every `x in B_1`, by Fubini. At each such point the value of the
collision operator is one member of `Z_{t,v}` projected on the phase
`e^{ik dot x}`. Consequently

\[
 \operatorname{Re}(e^{i\theta}B(t,v))
 \le \sup_{z\in Z_{t,v}}\operatorname{Re}(e^{i\theta}z)+H
 \quad\hbox{for every }\theta.                    \tag{FTA2.2}
\]

To justify every phase despite the essential source bound, both sides are
continuous in `theta`. A strict failure at one phase would persist on an
open phase interval, whose inverse image inside `B_1` has positive volume
because `|k|>pi`. This contradicts the almost-everywhere assertion in `x`.
Applying the elementary separating-hyperplane characterization of the
distance to a closed convex set gives

\[
 \operatorname{dist}(B(t,v),Z_{t,v})\le H.           \tag{FTA2.3}
\]

For completeness, a countable approximate selection produces a jointly
measurable coefficient, rather than an unrecorded pointwise choice. For
rational `theta`, define the even bang-bang coefficient

\[
 b_\theta(t,v,w)=
 \begin{cases}
 \Lambda,&\operatorname{Re}(e^{-i\theta}\delta_w^2F(t,v))>0,\\
 \lambda,&\operatorname{Re}(e^{-i\theta}\delta_w^2F(t,v))\le0.
 \end{cases}
 \tag{FTA2.4}
\]

Its integral value maximizes the corresponding support functional. The
closed convex hull of the values for rational angles equals `Z_{t,v}`:
approximate any support direction by rational angles and use boundedness of
the integral values at this fixed base. Thus the finite rational convex
combinations of these coefficients have integral values dense in `Z_{t,v}`.
Enumerate those combinations. For any `epsilon>0`, choose the first whose
integral is at distance less than `H+epsilon` from `B`. Its index is
measurable, since all candidate integrals are measurable. On the null set
where FTA2.3 has not been obtained choose `lambda`.

This yields an even measurable coefficient `b_epsilon(t,v,w)` in the
original ellipticity interval, **independent of position**, and

\[
 \partial_tF+i(k\cdot v)F=L_{b_\epsilon}F+R_\epsilon,
 \qquad |R_\epsilon|\le H+\epsilon
 \quad\hbox{almost everywhere in }(0,1]\times B_1.
 \tag{FTA2.5}
\]

Extend the coefficient by `lambda` outside its time/velocity equation
region. Borel representative repair, symmetrization and clipping preserve
the equation almost everywhere. Clipping an exceptional exterior amplitude
to the disk `|F|<=M` likewise changes no almost-everywhere equation, by
Fubini, and gives a bounded representative. Interior continuity supplies
the same pointwise bound at equation bases.

One immediate consequence, separately from the sharper amplitude estimate,
is that XH5's position-independent Holder theorem applies to the original
real `f`, with source `Re(e^{ik dot x}R_epsilon)`. Its constants are
independent of `epsilon`. Letting `epsilon` decrease proves the target-shaped
Holder estimate for the stated single-mode class. This is not a
mode-by-mode argument for general solutions.

## FTA3. A localized one-block estimate without exterior regularity

Choose a structural `A` such that

\[
 C_0e^{-c_0A}\le q:=1/2,
 \qquad \tau=A|k|^{-a}.                            \tag{FTA3.1}
\]

Fix a terminal time `t_* in [1/2,1)`; we will work between `1/4` and `t_*`
and at velocities in `B_{5/8}`. Replace
`b_epsilon` by `lambda` below a cutoff `zeta`. On these compact bases,

\[
 |L_{b_{\epsilon,\zeta}}F-L_{b_\epsilon}F|
 \le C(\Lambda-\lambda)
 \|D_v^2F\|_{\infty,[1/4,t_*]\times\overline B_{3/4}}
 \zeta^{2-\sigma}=:e_\zeta\longrightarrow0.
 \tag{FTA3.2}
\]

The cutoff is taken smaller than the fixed gap to `B_{3/4}`. The finite
derivative constant belongs to the individual solution and is eliminated
before the final estimate. If desired the initial time `1/4` can be
replaced by a slightly larger fixed value and the final endpoint recovered
by continuity.

Let `1/2<=r<r+delta<=5/8`, and set

\[
 m_r(t)=\sup_{|v|\le r}|F(t,v)|.
\]

Use a smooth cutoff `chi`, equal to one on `B_{r+3delta/4}` and supported
in `B_{r+delta}`, and set `G=chi F`. This is a globally bounded classical
test on the time interval in question, with compact velocity support; it
requires no derivatives of the exterior amplitude. Stop the actual cutoff
velocity process when it leaves `B_{r+delta/2}`, writing this exit time as
`theta`. Before that exit, the difference between `L G` and `L F` is a
tail separated by at least `delta/4`. Hence the backward Feynman--Kac
formula for the imaginary potential, stopped at `tau wedge theta`, has
source bounded by

\[
 H+\epsilon+e_\zeta+C M\delta^{-\sigma}.           \tag{FTA3.3}
\]

Every complex exponential in this formula has modulus one. The source
bound holds almost everywhere, which is sufficient: at each positive
elapsed time the cutoff velocity law has a density by conditioning on its
last finite proposal and using the independent additive stable increment
after that proposal. Tonelli gives zero occupation of all spacetime null
sets, including for the stopped law.

Uniformly over the same cutoff kernels and all starts in `B_r`,

\[
 \mathbb P(\theta\le\tau)\le C\tau\delta^{-\sigma}.
 \tag{FTA3.4}
\]

Here is a direct proof. Jumps larger than a fixed multiple of `delta` have
total rate at most `C Lambda delta^{-sigma}`. After deleting those jumps,
the velocity displacement is a martingale, by increment evenness, with
quadratic variation expectation at most `C Lambda tau delta^{2-sigma}`.
Doob's inequality bounds the probability that its supremum exceeds a
fixed multiple of `delta` by `C Lambda tau delta^{-sigma}`. Add the
large-jump probability. This argument is valid for every `0<sigma<2` and
does not delete any noise from the actual process used in the estimate.

Compare the stopped representation with the unrestricted Fourier expression
having terminal test `G(t-tau,.)`. They agree on `{theta>tau}`. Their two
terminal contributions on the exit event differ in modulus by at most
`2M`; the stopped source contributes at most `tau` times FTA3.3. Applying
FTA1.4 and FTA3.1 therefore gives

\[
 m_r(t)\le q\,m_{r+\delta}(t-\tau)
       +C\tau\delta^{-\sigma}M
       +\tau(H+\epsilon+e_\zeta),
 \qquad t-\tau\ge1/4.                             \tag{FTA3.5}
\]

The important features are that the contraction `q` is independent of the
velocity margin, while the localization loss is only its explicit power
`delta^{-sigma}`. No conditional assertion is made about the law given the
successful no-exit event.

## FTA4. Geometric radius allocation removes the logarithmic loss

Set

\[
 D=\frac18(1-q^{1/(2\sigma)}),\qquad
 \delta_j=Dq^{j/(2\sigma)},\qquad
 r_0=1/2,\quad r_{j+1}=r_j+\delta_j.
 \tag{FTA4.1}
\]

Then `r_j<5/8` for every finite `j`. The exact weighted error sum is finite:

\[
 \sum_{j\ge0}q^j\delta_j^{-\sigma}
 =D^{-\sigma}\sum_{j\ge0}q^{j/2}
 =\frac{D^{-\sigma}}{1-\sqrt q}.                   \tag{FTA4.2}
\]

Take `t=t_*>=1/2`, assume `tau<=1/8`, and let

\[
 N=\left\lfloor\frac{t-1/4}{\tau}\right\rfloor.
\]

All `N` applications of FTA3.5 occur on the fixed compact time interval
`[1/4,t_*]`. Iterating gives

\[
 m_{1/2}(t)
 \le q^N M+C\tau M
       +\frac{\tau}{1-q}(H+\epsilon+e_\zeta).      \tag{FTA4.3}
\]

Although the last velocity margins can be extremely small, `N` is finite
for the fixed `k`; all cutoffs and stopped formulas used above are
legitimate. No bound on their derivatives enters FTA4.3. First let `zeta`
decrease to zero for this fixed solution, `k`, and `epsilon`; then let
`epsilon` decrease to zero. Finally,

\[
 q^N\le q^{-1}\exp\left(-\frac{|\log q|}{4\tau}\right)
 \le C\tau\quad (0<\tau\le1/8).
\]

Substitution of FTA3.1 proves FTA1.2 for every `t_*<1`, with a constant
independent of `t_*`; an available one-sided value at `t=1` follows by
continuity. The constant is uniform in the
original position-dependent coefficient. In particular, the argument
does not use a modulus of continuity of that coefficient or a derivative
bound of `F` in the final estimate.

For the spatial Holder consequence, use

\[
 |f(t,x,v)-f(t,y,v)|
 \le |F(t,v)|\min\{2,|k|\,|x-y|\}
 \le C(M+H)|x-y|^a,
\]

since `0<a<1` and `min(2,z)<=2z^a`.

## FTA5. Sharpness within the single-mode class

Fix a real `psi in C_c^infty(R^d)` with `psi(0)=1`, supported in `B_2`.
Let `k=K e_1`, `K` increase to infinity, and put

\[
 r=K^{-1/(1+\sigma)},\qquad A=r^\sigma,
 \qquad F_K(v)=A\psi(v/r),\qquad
 f_K(t,x,v)=A\cos(Kx_1)\psi(v/r).
 \tag{FTA5.1}
\]

Use the constant admissible kernel `lambda |w|^{-d-sigma}` and define the
classical source by the PDE. The collision term has uniform supremum
because `A r^{-sigma}=1`. The transport term has uniform supremum because
`K r A=1` and `y psi(y)` is bounded. Thus `M_K+H_K` is uniformly bounded,
while

\[
 |F_K(0)|=K^{-\sigma/(1+\sigma)}.
\]

No strictly larger uniform power of `|k|^{-1}` can replace `a` in FTA1.2.
At `v=0`, two interior positions separated by `pi/K` have value difference
`2A`, so the corresponding spatial exponent cannot be increased either.
This is a single-mode version of the scaling ceiling CP1, not a
counterexample to the existence of a smaller universal Holder exponent.

## FTA6. Scope and remaining mathematical issue

The new useful interface is FTA3.5--FTA4.3: any cutoff-uniform Fourier block
contraction with kinetic rate `|k|^a` automatically gives a sharp local
bounded-source estimate, without logarithmic loss or exterior regularity.
The same argument applies to a complex equation already given with a
position-independent kernel, without the single-mode reconstruction step.

The realization FTA2 relies on a circle of scalar projections of one
complex vector. For several spatial modes, the original equation offers
only the projections traced by their common spatial phases. It does not
supply every supporting direction of the joint complex amplitude space.
The selected coefficient for one mode therefore cannot be asserted to
realize all modes simultaneously. The repository's multiharmonic
realization obstruction is consistent with this limitation.

The exact full-target remaining obligation is unchanged: prove a
coefficient-uniform oscillation reduction for arbitrary bounded classical
solutions, or construct an admissible sequence violating every positive
Holder exponent. FTA1 rules out one broad high-frequency solution ansatz;
it neither supplies the required same-record spatial comparison nor
uniform projected occupation for general kernels.
