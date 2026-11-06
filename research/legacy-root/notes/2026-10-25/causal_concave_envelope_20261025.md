# Causal velocity-concave majorants: construction and geometric test

**Status.** Author-checked auxiliary construction and counterexample. The
candidate envelope was suggested by the backward-coupling worker; the finite
tree construction and the explicit subcritical obstruction below are this
worker's derivations. The exact target remains unresolved. In particular,
CCE4 refutes only the stated subcritical geometric inequalities, not estimates
with a sufficiently high integrability exponent, not a source-sensitive
estimate retaining an essential supremum, and not the target.

## CCE1 — A finite-tree definition requiring no stochastic existence theorem

Let `u:[0,T] x R^d x closed(B_R) -> [0,M]` be continuous, with `u=0` at
time zero and on the velocity boundary, and with spatial support in `B_L`.
Starting at `(t,x,v)`, consider finite rooted trees with two permissible
nonterminal operations:

1. **Backward waiting:** replace `(t,x,v)` by `(t-delta,x-delta v,v)`, with
   `0<=delta<=t`.
2. **Velocity splitting:** replace `(t,x,v)` by finitely many children
   `(t,x,v_i)` with weights `theta_i>=0`, `sum theta_i=1`,
   `sum theta_i v_i=v`, and `v_i` in the closed velocity ball.

The reward of a tree is the weighted sum of `u` at its terminal leaves. Define
`Gamma(t,x,v)` as the supremum of these rewards, including immediate stopping.
Every branch has total waiting time at most the original `t`.

This immediately gives

\[
 u\le\Gamma\le M,\qquad \Gamma(0,x,v)=0,
 \qquad \Gamma(t,x,v)=0\quad (|x|>L+Rt).
 \tag{CCE1.1}
\]

Prepending a split proves concavity in `v`. Prepending a wait proves

\[
 \Gamma(t,x,v)\ge\Gamma(t-\delta,x-\delta v,v),
 \tag{CCE1.2}
\]

which is the causal inequality `T Gamma>=0`. At an extreme point of the
closed Euclidean velocity ball every split is trivial, so the zero velocity
boundary data are preserved.

The construction is the least majorant with these properties. Indeed, if
`W>=u`, `W` is velocity-concave, and `W` satisfies (CCE1.2), induction from
the leaves of any finite tree bounds its reward by `W` at the root. Taking
the supremum proves `Gamma<=W`. This minimality is the exact dynamic-program
property used here. No Markov selection or optimizer is assumed.

## CCE2 — Continuity and the smooth complementarity statement

The envelope is continuous on the interior. Spatial translations preserve
all trees. For a time perturbation, translate all node times and trim branches
that reach time zero; the changed rewards are controlled by the uniform
modulus of `u`, since `u` vanishes uniformly at time zero.

For the velocity variable, fix an interior velocity `v` with margin
`m=R-|v|>0`, and let `|v'-v|<m`. Put

\[
 \delta=|v'-v|/m,\qquad
 b=v+(v'-v)/\delta,\qquad S(w)=(1-\delta)w+\delta b.
\]

Then `|b|<=R`, `S` maps the closed ball into itself, `S(v)=v'`, and it
preserves all barycentric splitting identities. Applying it to every velocity
of a tree changes a terminal velocity by at most `2R delta` and a terminal
position by at most `2RT delta`. The modulus of `u` bounds the reward
difference, uniformly over the trees. Reverse the roles of `v,v'` to obtain
two-sided continuity. The case `v'=v` requires no map.

There is also continuity up to the velocity boundary. If `e=v/|v|`, the
weighted mean terminal velocity of any tree is `v`; hence

\[
 \mathbb P_{\rm tree}(|V_{\rm leaf}-Re|\ge a)
 \le \frac{2R(R-|v|)}{a^2}.
\]

Here the elementary inequality
`R-e dot w >= |w-Re|^2/(2R)` holds for `|w|<=R`. Since `u` is uniformly
small close to the velocity boundary, first sending `|v|` to `R` and then
`a` to zero proves the claimed zero trace.

At a point of an open region where `Gamma` is `C^1` in `(t,x)` and `C^2`
in `v`, its constraints give

\[
 T\Gamma\ge0,\qquad H=-D_v^2\Gamma\ge0.
\]

Minimality implies the following **smooth complementarity** assertion:

\[
 (T\Gamma)\det H=0\qquad\hbox{where }\Gamma>u.
 \tag{CCE2.1}
\]

For if both factors were strictly positive at an off-contact point,
continuity would leave a neighborhood where `Gamma-u`, `T Gamma`, and the
smallest eigenvalue of `H` all have positive margins. Subtracting a sufficiently
small smooth nonnegative compactly supported bump in that neighborhood
preserves the majorant, causal, and concavity constraints while lowering the
envelope. Global concavity and causal monotonicity are preserved because the
perturbation vanishes smoothly outside the neighborhood and the corresponding
distributional inequalities keep their signs. This contradicts CCE1.

No global `C^2` regularity, viscosity obstacle theorem, Alexandrov chain rule,
or measure-valued interpretation of (CCE2.1) is asserted. Such an extension
must be proved before integrating a normal-map formula over a nonsmooth
envelope.

## CCE3 — The local contact source interface and a nonlocal warning

For comparison only, suppose `u` satisfies the local inequality
`Tu-a:D_v^2u<=g`, with `a>=lambda I`. At a smooth contact `u=Gamma`,

\[
 Tu=T\Gamma,\qquad -D_v^2u\ge H,
 \qquad g\ge T\Gamma+\lambda\operatorname{tr}H.
\]

The arithmetic-geometric mean inequality gives

\[
 (T\Gamma)\det H
 \le \lambda^{-d}\left(\frac{g}{d+1}\right)^{d+1}.
 \tag{CCE3.1}
\]

This suggests a geometric envelope estimate involving the product in
(CCE2.1). CCE4 below shows that its integrability exponent matters.

For the actual nonlocal equation, contact domination gives `L u<=L Gamma`
only after the majorant and its extension dominate all velocity receivers.
A finite-scale nonlocal concavity gap can then enter the contact inequality.
It cannot simply replace `det H` in (CCE2.1): a velocity-affine face has
zero local curvature but generally nonzero nonlocal second differences
because jumps can leave the face. Thus off-contact vanishing of a proposed
nonlocal product needs a separate argument or a different envelope.

## CCE4 — Explicit subcritical obstruction for the geometric product

For every dimension `d>=1` and every exponent `0<q<d+1`, there are smooth
functions `Gamma_n` on `[0,1] x B_1 x B_1` such that

\[
 \Gamma_n\ge0,\qquad D_v^2\Gamma_n\le0,
 \qquad T\Gamma_n\ge0,
\]

with zero initial data, zero data near the entire spatial boundary, and zero
data on the velocity boundary, while

\[
 \sup\Gamma_n\longrightarrow1,
 \qquad
 \int\bigl[(T\Gamma_n)\det(-D_v^2\Gamma_n)\bigr]^q
       \,dt\,dx\,dv\longrightarrow0.
 \tag{CCE4.1}
\]

In particular, a bound of the supremum by any positive power of the
unweighted `L^1` integral of that product is false. This does not exclude a
bound using its `L^q` norm with `q>=d+1`.

**Construction.** For integers `n>=4`, put

\[
 \chi_n(t)=\frac{e^{nt}-1}{e^n-1},\qquad
 \rho_n(x)=\sqrt{|x|^2+n^{-4}}-n^{-2},\qquad
 \epsilon_n=e^{-n/2},\qquad
 A_n(t,x)=\chi_n(t)e^{-n\rho_n(x)}-\epsilon_n.
\]

Choose a smooth nondecreasing function `theta:R->[0,1]` with `theta=0`
on `(-infinity,0]` and `theta=1` on `[1,infinity)`, and define

\[
 H_n(r)=\int_0^r\theta(n^2 a)\,da,
 \qquad
 \Gamma_n(t,x,v)=H_n(A_n(t,x))(1-|v|^2).
 \tag{CCE4.2}
\]

Then `H_n=0` on the negative half-line, `0<=H_n'<=1`, and
`(r-n^{-2})_+<=H_n(r)<=r_+`. All functions in (CCE4.2) are smooth. Since
`|grad rho_n|<=1` and `chi_n'>=n chi_n`,

\[
 T\Gamma_n=(1-|v|^2)H_n'(A_n)e^{-n\rho_n}
   (\chi_n'-n\chi_n v\cdot\nabla\rho_n)\ge0.
 \tag{CCE4.3}
\]

Also `-D_v^2 Gamma_n=2H_n(A_n) I`. The initial and velocity boundary
conditions are immediate. For `|x|>=3/4`,
`rho_n(x)>=3/4-n^{-2}>1/2`, so `A_n<0` and the function vanishes. Finally,

\[
 \Gamma_n(1,0,0)\ge1-e^{-n/2}-n^{-2}.
\]

**Integral estimate.** Write `F_n=chi_n exp(-n rho_n)`. The bounds on
`H_n` and `H_n'` imply

\[
 Q_n:=(T\Gamma_n)\det(-D_v^2\Gamma_n)
 \le C_d F_n^d e^{-n\rho_n}(\chi_n'+n\chi_n).
\]

Uniformly for `n>=4`,

\[
 \chi_n(t)\le C e^{n(t-1)},\qquad
 \chi_n'(t)+n\chi_n(t)\le Cn e^{n(t-1)},
 \qquad e^{-n\rho_n(x)}\le e^{1/n}e^{-n|x|}.
\]

Consequently, for every fixed `q>0`,

\[
 \int Q_n^q
 \le C_{d,q}n^q
   \int_0^1 e^{-q(d+1)n(1-t)}dt
   \int_{\mathbb R^d}e^{-q(d+1)n|x|}dx
 \le C_{d,q}n^{q-d-1}.
 \tag{CCE4.4}
\]

This proves (CCE4.1). The example is an admissible causal-concave envelope
in the trivial sense of taking its own obstacle. Its actual local or
nonlocal source near the peak is of order `n`, so it is not a bounded-source
counterexample to the target.

## Exact remaining benchmark

A geometric bound using a sufficiently high power of
`(T Gamma) det(-D_v^2 Gamma)`, or a mixed bound retaining a source supremum,
is not decided by CCE4. Such an estimate would first need a rigorous
nonsmooth complementarity/normal-map formulation, and the nonlocal target
would additionally need an off-contact-vanishing nonlocal curvature
quantity. None of these remaining steps is filled by CCE1--4.
