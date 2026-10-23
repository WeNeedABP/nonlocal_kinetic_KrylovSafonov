# Two-law spatial overlap: a positive focusing benchmark and the hidden-state obstruction

**Status: written auxiliary results, self-review only; independent audit pending.** This note investigates the time-averaged spatial overlap premise of RV6 in `relative_variance.md`. It proves two-law overlap for the N10 exact-focus construction, including uniform terminal overlap despite its concentrated terminal spatial densities. It does not establish RV6's premise for the full kernel class, and it is not a result about the target backward Holder estimate.

Throughout, total variation is normalized to lie in `[0,1]`, so the overlap of two probability measures is `1-TV`. All processes here are actual existing processes. The reset construction below is asserted directly for the finite-shell processes already constructed in `invariant_measure_probe.md`; an extension to arbitrary merely measurable kernels would require an appropriate coupled-process existence theorem.

## OP1 — Uniform overlap for the closed scalar jump process

Fix `0<sigma<2`, `0<lambda<=Lambda`, bounded initial points `|y_i|<=B`, and a time interval `0<q_-<=q<=q_+<infinity`. Consider two laws of the **same** real scalar finite-shell process with generator

\[
G\phi(y)=\operatorname{PV}\int[\phi(y+w)-\phi(y)]b(y,w)|w|^{-1-\sigma}\,dw,
\qquad \lambda\le b\le\Lambda,
\]

where `b(y,w)=b(y,-w)`, and the perturbation from a fixed additive small-jump component has finite proposal rate. The coefficient, shell list, and finite proposal rate may vary across a family. Then there is `o>0`, depending only on `sigma,lambda,Lambda,B,q_-,q_+`, such that

\[
1-\|\mathcal L_{y_0}(Y_q)-\mathcal L_{y_1}(Y_q)\|_{\rm TV}
\ge o.
\tag{OP1.1}
\]

In particular the constant is independent of the number and frequencies of the shells and of their total proposal rate.

### Reset channel and coupling

The upper stable bound and increment symmetry give the maximal tail estimate

\[
\sup_{|y|\le B}\mathbb P_y\left(\sup_{s\le q_+}|Y_s|>R\right)
\le C_\sigma\Lambda q_+(R-B)^{-\sigma},
\tag{OP1.2}
\]

for sufficiently large `R>B`. This follows by separating jumps larger than `(R-B)/2` and applying the square-integrable martingale maximal inequality to the remaining compensated jumps. There is no first-moment assumption on the large jumps. Choose one fixed `R>=1` such that the right side is at most `1/8`. The interlacing representation can always be refined to put all increments of magnitude at least one in the finite-proposal part, so the reset increments used below are in that part without any shell-dependent enlargement of `R`.

When `|y|<=R`, use the destination interval `J=[3R,4R]`. For `z in J`, one has `2R<=z-y<=5R`, hence

\[
b(y,z-y)|z-y|^{-1-\sigma}\,dz
\ge \lambda(5R)^{-1-\sigma}\,dz
=\kappa H_J(dz),
\qquad
\kappa=\lambda 5^{-1-\sigma}R^{-\sigma},
\tag{OP1.3}
\]

where `H_J` is the uniform probability on `J`. Thus the generator contains the finite positive reset channel

\[
\kappa\mathbf1_{\{|y|\le R\}}
\left(\int_J\phi(z)H_J(dz)-\phi(y)\right).
\]

Remove this channel from each generator and drive the remainder separately until coupling. Since only a bounded-rate, bounded-away-from-zero increment channel was removed, the remaining finite-shell process is constructed by the same additive-small-noise and finite-proposal interlacing. The remainder need not be increment-even; the complete marginal generator is unchanged.

Use a common rate-`kappa` Poisson clock and a common uniform destination `Z in J` at every clock time. A coordinate inside `[-R,R]` resets to `Z`; a coordinate outside does nothing. If both coordinates are inside, both reset to the same value. At the first such simultaneous reset, couple all their subsequent randomness; because their generators are identical, they remain equal thereafter. Before that time, any reset of only one coordinate still has exactly the required marginal reset rate and distribution.

Let `tau_c` be the first simultaneous reset and `p(t)=P(tau_c<=t)`. Each marginal has the original law, irrespective of the coupling. The union bound from (OP1.2) therefore gives

\[
\mathbb P(|Y_t^0|\le R,|Y_t^1|\le R)\ge\tfrac34,
\qquad 0\le t\le q_+.
\]

The coupling-time hazard obeys, for almost every time,

\[
p'(t)=\kappa\mathbb P(t<\tau_c,|Y_t^0|\le R,|Y_t^1|\le R)
\ge\kappa(\tfrac34-p(t)).
\]

Consequently

\[
p(q)\ge\tfrac34(1-e^{-\kappa q})
\ge\tfrac34(1-e^{-\kappa q_-})=:o>0.
\tag{OP1.4}
\]

The coupling inequality proves (OP1.1). This is a direct two-law argument. It does not use density bounds, entropy, or an infinitesimal posterior-variance identity.

The same proof works for a shared time-dependent finite-proposal scalar generator with the same uniform ellipticity bounds, provided the two-coordinate interlacing is available. It does **not** allow an unobserved label to select different scalar generators after a reset.

## OP2 — Applying the coupling to N10 terminal spatial laws

Recall the actual real kinetic N10 process on `[0,T0]`, with `T0=3/4`, `a(t)=T0-t`, and

\[
K_N(t,x,v,v+w)=c_N b_N(x+a(t)v,a(t)w)|w|^{-1-\sigma},
\qquad t<T0.
\]

The constants `c_N` stay in a fixed positive compact interval, and the scalar coefficients `b_N` have fixed ellipticity bounds. The finite-shell construction gives an actual unique process from every deterministic bounded initial state. For

\[
Y_t=X_t+a(t)V_t,
\qquad
q_N(t)=c_N\int_0^t a(r)^\sigma dr,
\]

the generator closes exactly to `c_N a(t)^sigma G_N` on tests of `Y`. Thus `Y` has the common scalar Markov evolution `G_N` in clock `q_N`. At the focus,

\[
X_{T0}=Y_{T0},\qquad
q_N(T0)=c_N\frac{T0^{1+\sigma}}{1+\sigma}.
\]

For two arbitrary deterministic initial states satisfying `|x_i|+|v_i|<=B`, the scalar starts `y_i=x_i+T0 v_i` are uniformly bounded. The terminal clocks lie in a fixed interval `[q_-,q_+]` away from zero. OP1 gives

\[
1-\|\mathcal L_{(x_0,v_0)}(X_{T0})
       -\mathcal L_{(x_1,v_1)}(X_{T0})\|_{\rm TV}
\ge o>0,
\tag{OP2.1}
\]

uniformly over the N10 shell lists. The same lower bound holds for any two initial probability laws supported in that bounded set, by integrating the common coupling construction over their initial pair.

This verifies that N10 terminal density concentration is compatible with strong **relative** mixing. A concentrated common measure can be the common part. No comparison with Lebesgue measure is implicit in (OP2.1).

**Temporal limitation.** OP2.1 is a single-time statement and does not by itself verify RV6's time-integrated premise. Continuity of paths or weak continuity of laws cannot be substituted for uniform continuity in total variation. The next result uses N10's actual specified extension after the focus.

## OP3 — N10 has uniformly positive time-averaged spatial overlap after the focus

In N10 the kernel for `t>=T0` is the constant kernel `c_N a0 |w|^{-1-sigma}`, where `c_N a0` lies in a fixed compact subinterval of `(0,infinity)`. Fix

\[
0<u_1<u_2\le1-T0.
\]

For two initial laws supported in a fixed bounded set, there is a constant `o_1>0`, independent of the shell list and of the two initial laws, such that

\[
1-\|\mu_{T0+u}^{0,x}-\mu_{T0+u}^{1,x}\|_{\rm TV}
\ge o_1,
\qquad u_1\le u\le u_2.
\tag{OP3.1}
\]

Hence their time-integrated spatial overlap on this interval is at least `(u_2-u_1)o_1`.

### Uniform common part, without a heat-kernel citation

The uniform upper stable bound before `T0` gives tightness of both `(X_{T0},V_{T0})` from the bounded starts. Choose a fixed `R` with

\[
\mathbb P(|X_{T0}|+|V_{T0}|\le R)\ge\tfrac34
\]

for both laws and all `N`. This follows from the velocity maximal estimate and `X_t=X_0+int_0^t V_s ds` on its bounded-path event.

After the focus, independent additive noise gives

\[
X_{T0+u}=X_{T0}+uV_{T0}+Z_{N,u},
\]

where the scalar symmetric stable variable `Z_{N,u}` is independent of the state at `T0`. Its Levy measure is

\[
c_{N,u}|z|^{-1-\sigma}dz,
\qquad
c_{N,u}=c_Na_0\frac{u^{1+\sigma}}{1+\sigma}.
\]

Indeed the velocity jump at time `r` contributes `(u-r)w` to the spatial increment; transforming that jump measure and integrating over `r` gives the displayed coefficient. For `u in [u1,u2]`, it satisfies fixed bounds `0<c_-<=c_{N,u}<=c_+`.

Split this scalar stable variable into the independent small-jump part `S`, with `|z|<=1`, and the compound Poisson part with `|z|>1`. The small part has mean zero and variance at most `2c_+/(2-sigma)`. Choose a fixed `M0` such that `P(|S|<=M0)>=1/2`. The large-jump rate is `2c_{N,u}/sigma`. The event of exactly one positive large jump, with no other large jump, contributes the density

\[
e^{-2c_{N,u}/\sigma}c_{N,u}w^{-1-\sigma}\mathbf1_{\{w>1\}}\,dw.
\]

Let `M=R(1+u2)`, `A=M+M0+2`, and `J=[A,A+1]`. On the bounded-state event, the pre-noise shift `b=X_{T0}+uV_{T0}` lies in `[-M,M]`. For `x in J` and `|S|<=M0`, the needed positive jump `w=x-b-S` lies in

\[
[2,D],\qquad D=2M+2M0+3.
\]

Consequently the spatial noise has a subdensity at every such `x-b` bounded below by

\[
k_0=\tfrac12e^{-2c_+/\sigma}c_-D^{-1-\sigma}>0.
\]

Integrating over the bounded-state event gives, as measures,

\[
\mu_{T0+u}^{i,x}(dx)\ge\tfrac34 k_0\mathbf1_J(x)dx,
\qquad i=0,1.
\]

Thus (OP3.1) holds with `o1=(3/4)k0`, since `J` has length one. This proof does not need OP2.1; it separately demonstrates why the specified N10 continuation cannot be an RV6 overlap counterexample.

The same argument applies to any uniformly controlled prehistory followed by a fixed positive interval of additive velocity-stable noise. It does not apply when the full state-dependent coefficient continues throughout the observation interval.

## OP4 — Exact failure of the naive closed-shear interface for the full class

For a general coefficient, `Y=X+a(t)V` with `a(t)=T0-t` still has zero transport drift and jump increment `a(t)w`. But its jump coefficient may depend on the hidden velocity. This is a genuine Markov-closure obstruction, even for a smooth scalar-increment coefficient.

When `lambda<Lambda`, choose a smooth positive bounded function `A(v)` with values in `[lambda,Lambda]` and `A(v0)!=A(v1)`. The actual kinetic process with kernel

\[
K(x,v,v+w)=A(v)|w|^{-1-\sigma}
\]

has an explicit construction: for a symmetric stable process `S` with generator `L0`, let `C(r)=int_0^r A(S_l)^{-1}dl`, set `V_t=S_{C^{-1}(t)}`, and set `X_t=x0+int_0^t V_s ds`. The clock is strictly increasing and bi-Lipschitz because `A` has fixed positive bounds; changing time in the stopped Dynkin identity for `S` gives the velocity generator `A(v)L0`. For a smooth test `psi(Y)`, at any fixed time `t<T0`,

\[
(\partial_t+v\partial_x+L)\psi(x+a(t)v)
=A(v)a(t)^\sigma L_0\psi(y).
\tag{OP4.1}
\]

Take two phase states `(x_i,v_i)` satisfying `x_i+a(t)v_i=y`. Unless `L0 psi(y)=0`, the right side of (OP4.1) has different values at the two states. Therefore no scalar generator depending only on `(t,y)` governs both laws from these states. In particular one cannot couple their scalar futures merely by resetting them to a common value of `Y`.

This is not a counterexample to spatial overlap: the underlying smooth coefficient may itself mix well. It refutes the particular inference "nondegenerate jumps in the shear imply a shared scalar mixing semigroup." Markovian projection separately for each law would produce coefficients conditioned on that law's hidden velocity, and those coefficients need not agree. OP1 requires agreement, not merely common ellipticity constants.

For the same reason, resetting velocity to a common value while the positions differ does not synchronize a general kinetic pair. A usable full-class coupling must either erase both phase coordinates or control the accumulated mismatch while the two coordinates remain different. No such estimate is proved here.

## Exact remaining obligation

RV6 asks for a fixed positive lower bound on

\[
\int_I\left(1-\|\mu_t^{0,x}-\mu_t^{1,x}\|_{\rm TV}\right)dt
\]

for two laws of the same full kinetic evolution from nearby bounded initial states, with appropriate localization. OP1--OP3 show that the current concentration construction does not defeat this premise and that a relative common part is a natural quantity. OP4 isolates why the obvious scalar-reset proof does not establish it for the full class. No pair-law counterexample to RV6 and no uniform full-class overlap theorem have been obtained.
