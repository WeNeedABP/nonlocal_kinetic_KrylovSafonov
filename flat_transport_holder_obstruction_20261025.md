# A smooth arbitrarily small transport perturbation can destroy backward Holder regularity

Version FTO1, 25 October 2026. Author: `/root/compactness_rigidity`.
**Complete auxiliary counterexample candidate; review requested.** This changes
the transport from v to F(v). It is NOT a counterexample to the exact target.
Its purpose is to test whether the cone uncertainty in calibrated-envelope
arguments may be treated as an arbitrary small position-drift error. The answer
is negative even for backward Holder estimates, not only forward occupation.

## FTO1 — Exact modified statement

Fix d=1, any sigma in(0,2), any constant a>0, and any beta in(0,1/4). There is a
single smooth bounded F:R->R such that

\[
 |F(v)-v|\le\beta\quad(|v|<1),\qquad
 F(v)=0\quad(|v|\le\beta/4),                         \tag{FTO1.1}
\]

and all derivatives of F are bounded. For the fixed constant kernel
K(v,v+w)=a|w|^(-1-sigma), there is a sequence of bounded smooth classical
solutions of

\[
 \partial_tf+F(v)\partial_xf=L_\sigma f
                                                               \tag{FTO1.2}
\]

on the whole strip[0,1] times R times R, with |f|<=1 and zero source, whose
interior ordinary C^alpha seminorms tend to infinity for EVERY alpha>0. The
coefficient F and the ellipticity tuple are fixed as the sequence varies.
Thus replacing v by an arbitrary smooth uniformly beta-close transport field
inside Q does not preserve the requested uniform Holder conclusion.

To construct F, choose an even smooth cutoff chi that equals one on
[-beta/4,beta/4] and zero outside[-beta/2,beta/2], with0<=chi<=1. On[-1,1] put
F(v)=v(1-chi(v)). Its distance from v is at most beta/2. Extend it smoothly to
be bounded and constant outside a larger compact interval, retaining the given
values on[-1,1]. The extension is an auxiliary global dynamics choice; the
closeness assertion concerns exactly the comparison velocity domain|v|<1.

## FTO2 — A fixed positive ballistic atom

Let Z be the symmetric stable Levy process with generator

\[
 L_\sigma\phi(v)
 =\operatorname{P.V.}\int[\phi(v+w)-\phi(v)]a|w|^{-1-\sigma}dw.
\]

Fix t_*=3/4 and start V_0=0, V_t=Z_t. The event

\[
 A=\{\sup_{0\le s\le t_*}|Z_s|<\beta/4\}
                                                               \tag{FTO2.1}
\]

has strictly positive probability p, depending on sigma,a,beta but not on any
spatial frequency. Here is an elementary justification. Split Z into independent
jumps of size at least ell and a compensated symmetric small-jump martingale,
with ell<beta/16. The former component has no jump up to t_* with probability
exp(-t_* int_{|w|>=ell} a|w|^(-1-sigma)dw)>0. The latter has second moment

    t_* int_{|w|<ell} w² a|w|^(-1-sigma)dw
       =2a t_* ell^(2-sigma)/(2-sigma).

Choose ell so small that Doob's L2 inequality bounds its probability of reaching
beta/4 by at most1/2. Independence gives P(A)>0. Symmetric compensation has no
additional drift at any sigma; this argument also covers sigma=1 and sigma<1.

Define

\[
 Y=\int_0^{t_*}F(Z_s)ds.
\]

On A, Y=0. Its law mu consequently has an atom at zero of mass at least p.
The same is true of its pushforward to the circle R/(2pi Z).

## FTO3 — An elementary Fourier consequence of that atom

Let a_n=E exp(-inY), n a positive integer. Then

\[
 \frac1N\sum_{n=1}^N|a_n|^2
 =\iint \left(\frac1N\sum_{n=1}^N e^{-in(y-z)}\right)
                                  \mu(dy)\mu(dz).
\]

The expression in parentheses has absolute value at most one and converges to
one when y-z belongs to2pi Z and to zero otherwise. Dominated convergence gives

\[
 \lim_{N\to\infty}\frac1N\sum_{n=1}^N|a_n|^2
 = (\mu\otimes\mu)\{y-z\in2\pi\mathbb Z\}\ge p^2. \tag{FTO3.1}
\]

In particular there are arbitrarily large integers n with |a_n|>=p/2. This
argument does not presume that the rest of the distribution has a density, and
does not require pointwise decay of its other Fourier contributions.

## FTO4 — The actual bounded classical solutions

For each integer n define

\[
 \phi_n(t,v)=\mathbb E\exp\left(-in\int_0^tF(v+Z_s)ds\right).
                                                               \tag{FTO4.1}
\]

Then |phi_n|<=1 and phi_n(0,v)=1. Since F and all its derivatives are bounded,
differentiation under the expectation gives continuous bounded derivatives of
all orders in v, for each fixed n and t in[0,1]. For example the first derivative
is the original exponential times -in int_0^t F'(v+Z_s)ds inside the expectation;
higher derivatives are finite polynomial combinations of similarly bounded
integrals. Dominated convergence gives their joint continuity in(t,v), using
stochastic continuity of Z and its cadlag paths. The same boundedness also makes
the nonlocal generator on phi_n absolutely convergent in centered-difference
form, continuous, and locally uniformly dominated.

The Markov property supplies the Feynman-Kac semigroup identity

\[
 \phi_n(t+h,v)=\mathbb E\left[
 e^{-in\int_0^hF(v+Z_s)ds}\,\phi_n(t,v+Z_h)\right].
\]

The generator expansion for bounded C2 functions, together with bounded
continuous F, therefore gives

\[
 \partial_t\phi_n=L_\sigma\phi_n-inF(v)\phi_n.     \tag{FTO4.2}
\]

For clarity, the expansion's potential term follows from
h^(-1)(exp(-in int_0^hF(v+Z_s)ds)-1)->-inF(v) in L1 by boundedness and stochastic
continuity. The stable semigroup term converges to L_sigma phi_n by the
classical bounded-C2 jump formula. Joint continuity of the displayed generator
then gives the time derivative throughout the positive time interval. Thus no
unverified regularity theorem for rough coefficients is used.

For each n selected by FTO3, choose theta_n=arg a_n and set

\[
 f_n(t,x,v)=\operatorname{Re}
       \{e^{inx-i\theta_n}\phi_n(t,v)\}.           \tag{FTO4.3}
\]

These functions are bounded by one and are classical (indeed smooth in x,v,
with the required time regularity). Equation FTO4.2 proves FTO1.2. At the fixed
interior time and velocity,

\[
 f_n(t_*,x,0)=|a_n|\cos(nx).
\]

For n large, both x=0 and x=pi/n lie in(-1/2,1/2), so their function values differ
by2|a_n|>=p while their Euclidean spacetime-velocity distance is pi/n. Hence

\[
 [f_n]_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \ge p(n/\pi)^\alpha\longrightarrow\infty
       \quad\text{for every }0<\alpha<1.             \tag{FTO4.4}
\]

For the standard higher-order spaces C^{k,gamma}, k>=1 and0<gamma<1, apply the same phase-pair calculation to partial_x^k f_n; its oscillation amplitude is at least p n^k and its gamma seminorm diverges. For integer order k>=1, the supremum of |partial_x^k f_n| is at least(p/2)n^k. Thus the assertion also holds for every positive higher regularity exponent under the standard derivative-based convention.

All parameters and F are fixed. This is the correct all-exponent negation for
the MODIFIED transport problem.

## Interface with the original target

The target has F(v)=v exactly. That map has no flat velocity interval, so the
ballistic event in FTO2 does not create a deterministic integrated position.
FTO therefore refutes no part of the target. It does rule out any proposed step
that replaces exact transport by an unrestricted uniformly small smooth
position drift and invokes a Holder estimate depending only on that drift's
amplitude. The missing quantitative structure of a contact-generated transport
map must be proved and used, rather than replaced by generic amplitude control.
